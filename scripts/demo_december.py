"""Sunum demosu: Aralık 2026 dosyasını üretir veya yüklenen Aralık verisini geri alır.

python -m scripts.demo_december create   -> data/demo_aralik.xlsx dosyasını oluşturur
python -m scripts.demo_december reset    -> Aralık 2026 faturalarını ve uyarılarını siler (provadan sonra)
"""

import random
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Font, PatternFill

from app.database import SessionLocal
from app.models.anomaly import Anomaly
from app.models.invoice import Invoice
from app.models.meter import Meter
from app.services.benchmark_service import refresh_efficiency_scores

PERIOD = "2026-12"
OUTPUT = Path(__file__).resolve().parent.parent / "data" / "demo_aralik.xlsx"
HEADERS = ["subscriber_no", "billing_period", "resource_type", "consumption_amount", "total_cost_tl"]

# README 19.1'deki senaryolar: abone no -> önceki 6 dönem ortalamasına göre çarpan
SCENARIOS = {
    "SU-103": 1.60,   # Merkez Kütüphane: gizli su kaçağı
    "ELK-102": 1.18,  # Kampüs Yemekhane: mesai dışı açık iklimlendirme
    "SU-113": 0.30,   # Öğrenci İşleri Daire Binası: arızalı sayaç
}


def create(db) -> None:
    rng = random.Random(42)
    rows = []
    for meter in db.query(Meter).order_by(Meter.building_id, Meter.resource_type):
        history = (
            db.query(Invoice)
            .filter(Invoice.meter_id == meter.meter_id, Invoice.billing_period < PERIOD)
            .order_by(Invoice.billing_period.desc())
            .limit(6)
            .all()
        )
        if not history:
            continue
        consumption = [float(i.consumption_amount) for i in history]
        unit_price = sum(float(i.total_cost_tl) for i in history) / sum(consumption)
        factor = SCENARIOS.get(meter.subscriber_no, rng.uniform(0.98, 1.04))
        amount = round(sum(consumption) / len(consumption) * factor, 2)
        resource = getattr(meter.resource_type, "value", meter.resource_type)
        rows.append([meter.subscriber_no, PERIOD, resource, amount, round(amount * unit_price, 2)])

    rows.append(list(rows[0]))  # mükerrer satır
    rows.append(["ELK-999", PERIOD, "ELECTRICITY", 8450.0, 28307.5])  # tanımsız abone no

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Invoices"
    sheet.append(HEADERS)
    for row in rows:
        sheet.append(row)
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="0C3C3E")
    for column in "ABCDE":
        sheet.column_dimensions[column].width = 22
    sheet.freeze_panes = "A2"
    workbook.save(OUTPUT)
    print(f"{OUTPUT.name} oluşturuldu: {len(rows)} satır.")


def reset(db) -> None:
    ids = [row[0] for row in db.query(Invoice.invoice_id).filter(Invoice.billing_period == PERIOD)]
    alerts = db.query(Anomaly).filter(Anomaly.invoice_id.in_(ids)).delete(synchronize_session=False)
    db.query(Invoice).filter(Invoice.invoice_id.in_(ids)).delete(synchronize_session=False)
    db.commit()
    refresh_efficiency_scores(db)
    print(f"Aralık 2026 geri alındı: {len(ids)} fatura ve {alerts} uyarı silindi.")


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) == 2 else ""
    if command not in ("create", "reset"):
        sys.exit(__doc__)
    session = SessionLocal()
    try:
        (create if command == "create" else reset)(session)
    finally:
        session.close()
