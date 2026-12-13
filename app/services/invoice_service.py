"""Fatura kaydı ve listeleme. Formdan ve dosyadan gelen faturalar aynı analizden geçer."""

from datetime import datetime, timezone
from statistics import mean

from sqlalchemy.orm import Session

from app.models.anomaly import Anomaly
from app.models.building import Building
from app.models.invoice import EntryMethod, Invoice
from app.models.meter import Meter
from app.schemas.invoice import InvoiceCreate, InvoicePreviewRequest
from app.services.anomaly import WINDOW, AnomalyResult, detect
from app.services.benchmark_service import refresh_efficiency_scores


class MeterNotFound(Exception):
    pass


class DuplicateInvoice(Exception):
    pass


def consumption_history(db: Session, meter_id: int, before_period: str) -> list[float]:
    """Sayacın verilen dönemden önceki tüketimleri, eskiden yeniye."""
    rows = (
        db.query(Invoice.consumption_amount)
        .filter(Invoice.meter_id == meter_id, Invoice.billing_period < before_period)
        .order_by(Invoice.billing_period.asc())
    )
    return [float(r[0]) for r in rows]


def invoice_exists(db: Session, meter_id: int, billing_period: str) -> bool:
    return (
        db.query(Invoice.invoice_id)
        .filter(Invoice.meter_id == meter_id, Invoice.billing_period == billing_period)
        .first()
        is not None
    )


def add_invoice(
    db: Session, data: InvoiceCreate, entry_method: EntryMethod, uploaded_by: int
) -> tuple[Invoice, AnomalyResult]:
    """Faturayı ekler, analiz eder, gerekirse anomali açar. Commit çağırana aittir."""
    if invoice_exists(db, data.meter_id, data.billing_period):
        raise DuplicateInvoice
    invoice = Invoice(**data.model_dump(), entry_method=entry_method.value, uploaded_by=uploaded_by)
    db.add(invoice)
    db.flush()
    result = detect(
        float(data.consumption_amount), consumption_history(db, data.meter_id, data.billing_period)
    )
    if result.is_anomaly:
        now = datetime.now(timezone.utc).replace(tzinfo=None)
        db.add(Anomaly(invoice_id=invoice.invoice_id, status="OPEN", created_at=now))
    return invoice, result


def create_manual_invoice(db: Session, data: InvoiceCreate, uploaded_by: int) -> dict:
    if db.get(Meter, data.meter_id) is None:
        raise MeterNotFound
    invoice, result = add_invoice(db, data, EntryMethod.FORM, uploaded_by)
    db.commit()
    refresh_efficiency_scores(db)
    db.refresh(invoice)
    return {**{c.name: getattr(invoice, c.name) for c in Invoice.__table__.columns}, "anomaly_level": result.level}


def preview_invoice(db: Session, data: InvoicePreviewRequest) -> dict:
    """Kaydetmeden, gerçek anomali motoruyla sonucu hesaplar."""
    if db.get(Meter, data.meter_id) is None:
        raise MeterNotFound
    history = consumption_history(db, data.meter_id, data.billing_period)[-WINDOW:]
    result = detect(float(data.consumption_amount), history)
    return {
        "level": result.level,
        "average_consumption": round(mean(history), 2) if history else None,
        "deviation_pct": result.deviation_pct,
        "z_score": result.z_score,
        "compared_periods": len(history),
    }


def list_invoices(
    db: Session,
    building_id: int | None,
    meter_id: int | None,
    resource_type: str | None,
    billing_period: str | None,
    skip: int,
    limit: int,
) -> dict:
    query = (
        db.query(Invoice, Meter, Building)
        .join(Meter, Meter.meter_id == Invoice.meter_id)
        .join(Building, Building.building_id == Meter.building_id)
    )
    for column, value in (
        (Building.building_id, building_id),
        (Meter.meter_id, meter_id),
        (Meter.resource_type, resource_type),
        (Invoice.billing_period, billing_period),
    ):
        if value is not None:
            query = query.filter(column == value)
    total = query.count()
    rows = (
        query.order_by(Invoice.billing_period.desc(), Building.building_name, Meter.resource_type)
        .offset(skip)
        .limit(limit)
    )
    return {
        "total": total,
        "items": [
            {
                "invoice_id": i.invoice_id,
                "billing_period": i.billing_period,
                "building_id": b.building_id,
                "building_name": b.building_name,
                "meter_id": m.meter_id,
                "subscriber_no": m.subscriber_no,
                "resource_type": m.resource_type,
                "consumption_amount": float(i.consumption_amount),
                "total_cost_tl": float(i.total_cost_tl),
                "entry_method": i.entry_method,
            }
            for i, m, b in rows
        ],
    }
