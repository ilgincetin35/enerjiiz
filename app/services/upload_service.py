"""Excel ve CSV dosyasından toplu fatura yükleme (README 16)."""

import csv
from io import BytesIO, StringIO

import openpyxl
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.core.errors import translate_error
from app.models.invoice import EntryMethod
from app.models.meter import Meter
from app.schemas.invoice import InvoiceCreate
from app.services.benchmark_service import refresh_efficiency_scores
from app.services.invoice_service import DuplicateInvoice, add_invoice

REQUIRED_COLUMNS = ("subscriber_no", "billing_period", "resource_type", "consumption_amount", "total_cost_tl")
# README 16.1'deki Türkçe başlıklar da kabul edilir.
COLUMN_ALIASES = {
    "abone_no": "subscriber_no",
    "donem": "billing_period",
    "kaynak_turu": "resource_type",
    "tuketim": "consumption_amount",
    "tutar_tl": "total_cost_tl",
}


def _read_rows(content: bytes, is_csv: bool) -> list[tuple]:
    if is_csv:
        try:
            text = content.decode("utf-8-sig")
        except UnicodeDecodeError:
            text = content.decode("cp1254", errors="replace")
        delimiter = ";" if ";" in text.split("\n", 1)[0] else ","
        return [tuple(row) for row in csv.reader(StringIO(text), delimiter=delimiter)]
    try:
        workbook = openpyxl.load_workbook(BytesIO(content), data_only=True, read_only=True)
    except Exception as exc:
        raise ValueError("Excel dosyası okunamadı. Dosyanın .xlsx biçiminde olduğundan emin olun.") from exc
    sheet = workbook["Invoices"] if "Invoices" in workbook.sheetnames else workbook.worksheets[0]
    return list(sheet.iter_rows(values_only=True))


def _number(value) -> str:
    """Türkçe biçimi (1.250,50) standart sayıya çevirir."""
    text = str(value).strip()
    return text.replace(".", "").replace(",", ".") if "," in text else text


def import_invoices(db: Session, content: bytes, is_csv: bool, uploaded_by: int) -> dict:
    rows = _read_rows(content, is_csv)
    header = [str(h).strip().lower() if h is not None else "" for h in (rows[0] if rows else ())]
    index = {COLUMN_ALIASES.get(name, name): i for i, name in enumerate(header)}
    missing = [c for c in REQUIRED_COLUMNS if c not in index]
    if missing:
        raise ValueError(f"Dosyada şu sütunlar eksik: {', '.join(missing)}.")

    meters = {(m.subscriber_no, m.resource_type): m.meter_id for m in db.query(Meter)}
    errors: list[dict] = []
    valid: list[tuple[int, InvoiceCreate]] = []
    total = 0

    for row_number, row in enumerate(rows[1:], start=2):
        if all(v is None or str(v).strip() == "" for v in row):
            continue
        total += 1
        values = {c: row[index[c]] if index[c] < len(row) else None for c in REQUIRED_COLUMNS}
        empty = [c for c, v in values.items() if v is None or str(v).strip() == ""]
        if empty:
            errors.append({"row": row_number, "reason": f"Boş alan: {', '.join(empty)}."})
            continue
        subscriber_no = str(values["subscriber_no"]).strip()
        resource_type = str(values["resource_type"]).strip().upper()
        meter_id = meters.get((subscriber_no, resource_type))
        if meter_id is None:
            errors.append({"row": row_number, "reason": f"Tanımlı sayaç bulunamadı: {subscriber_no} ({resource_type})."})
            continue
        try:
            invoice = InvoiceCreate(
                meter_id=meter_id,
                billing_period=str(values["billing_period"]).strip(),
                consumption_amount=_number(values["consumption_amount"]),
                total_cost_tl=_number(values["total_cost_tl"]),
            )
        except ValidationError as exc:
            errors.append({"row": row_number, "reason": " ".join(translate_error(e) for e in exc.errors())})
            continue
        valid.append((row_number, invoice))

    # Geçmiş aylar önce işlenir; böylece her fatura kendinden önceki dönemlerle kıyaslanır.
    inserted = anomalies = 0
    for row_number, invoice in sorted(valid, key=lambda item: item[1].billing_period):
        try:
            _, result = add_invoice(db, invoice, EntryMethod.EXCEL, uploaded_by)
        except DuplicateInvoice:
            errors.append({"row": row_number, "reason": f"Bu sayacın {invoice.billing_period} faturası zaten kayıtlı."})
            continue
        inserted += 1
        anomalies += result.is_anomaly
    db.commit()
    if inserted:
        refresh_efficiency_scores(db)

    return {
        "total_rows": total,
        "inserted_count": inserted,
        "skipped_count": len(errors),
        "anomalies_detected": anomalies,
        "errors": sorted(errors, key=lambda e: e["row"]),
    }
