from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.anomaly import Anomaly
from app.models.building import Building
from app.models.invoice import Invoice
from app.models.meter import Meter
from app.services.anomaly import detect
from app.schemas.anomaly import AnomalyCloseRequest, AnomalyDetail, AnomalyResponse, ConsumptionPoint


def _calculate_suggested_saved_amount(db: Session, invoice: Invoice | None) -> Decimal | None:
    if invoice is None:
        return None

    stmt = (
        select(Invoice.total_cost_tl)
        .where(
            Invoice.meter_id == invoice.meter_id,
            Invoice.billing_period < invoice.billing_period,
        )
        .order_by(Invoice.billing_period.desc())
        .limit(6)
    )
    previous_costs = [Decimal(str(val)) for val in db.scalars(stmt).all() if val is not None]
    if not previous_costs:
        return None

    six_month_avg = sum(previous_costs, Decimal("0.00")) / Decimal(len(previous_costs))
    current_cost = Decimal(str(invoice.total_cost_tl))
    diff = current_cost - six_month_avg

    if diff <= Decimal("0.00"):
        return Decimal("0.00")

    return diff.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _to_anomaly_response(db: Session, anomaly: Anomaly) -> AnomalyResponse:
    invoice = anomaly.invoice or db.get(Invoice, anomaly.invoice_id)
    suggested = _calculate_suggested_saved_amount(db, invoice)
    meter = db.get(Meter, invoice.meter_id) if invoice else None
    building = db.get(Building, meter.building_id) if meter else None

    severity = "WARNING"
    dev_pct = None
    z_val = None
    desc = "Tüketim eşik sapması tespit edildi."

    if invoice and meter:
        prev_rows = (
            db.query(Invoice.consumption_amount)
            .filter(Invoice.meter_id == meter.meter_id, Invoice.billing_period < invoice.billing_period)
            .order_by(Invoice.billing_period.asc())
            .all()
        )
        history = [float(r[0]) for r in prev_rows if r[0] is not None]
        res = detect(float(invoice.consumption_amount), history)
        if res.level in ("WARNING", "CRITICAL"):
            severity = res.level
        dev_pct = round(res.deviation_pct, 1) if res.deviation_pct is not None else None
        z_val = round(res.z_score, 2) if res.z_score is not None else None
        unit = "kWh" if meter.resource_type == "ELECTRICITY" else "m³"
        amount = f"{float(invoice.consumption_amount):,.0f}".replace(",", ".")
        desc = f"Dönem tüketimi {amount} {unit}"
        if dev_pct is not None:
            direction = "üzerinde" if dev_pct > 0 else "altında"
            desc += f", önceki 6 dönem ortalamasının %{abs(dev_pct):.0f} {direction}"
        desc += "."

    return AnomalyResponse(
        anomaly_id=anomaly.anomaly_id,
        invoice_id=anomaly.invoice_id,
        status=anomaly.status,
        meter_no=meter.subscriber_no if meter else f"Sayaç #{invoice.meter_id if invoice else '?'}",
        building_id=building.building_id if building else None,
        building_name=building.building_name if building else None,
        billing_period=invoice.billing_period if invoice else None,
        resource_type=meter.resource_type if meter else None,
        severity=severity,
        deviation_pct=dev_pct,
        z_score=z_val,
        description=desc,
        intervention_note=anomaly.intervention_note,
        saved_amount_tl=anomaly.saved_amount_tl,
        suggested_saved_amount_tl=suggested,
        closed_at=anomaly.closed_at,
        closed_by=anomaly.closed_by,
        created_at=anomaly.created_at,
    )


class AnomalyNotFound(Exception):
    pass


class AnomalyAlreadyClosed(Exception):
    pass


def get_anomaly_detail(db: Session, anomaly_id: int) -> AnomalyDetail:
    anomaly = db.get(Anomaly, anomaly_id)
    if anomaly is None:
        raise AnomalyNotFound
    invoice = db.get(Invoice, anomaly.invoice_id)
    rows = (
        db.query(Invoice)
        .filter(Invoice.meter_id == invoice.meter_id, Invoice.billing_period <= invoice.billing_period)
        .order_by(Invoice.billing_period.desc())
        .limit(12)
        .all()
    )
    history = [
        ConsumptionPoint(
            billing_period=r.billing_period,
            consumption_amount=float(r.consumption_amount),
            total_cost_tl=float(r.total_cost_tl),
        )
        for r in reversed(rows)
    ]
    return AnomalyDetail(**_to_anomaly_response(db, anomaly).model_dump(), history=history)


def list_anomalies(db: Session, status: str | None = None) -> list[AnomalyResponse]:
    stmt = select(Anomaly).order_by(Anomaly.created_at.desc(), Anomaly.anomaly_id.desc())
    if status:
        stmt = stmt.where(Anomaly.status == status.upper())

    anomalies = db.scalars(stmt).all()
    return [_to_anomaly_response(db, item) for item in anomalies]


def close_anomaly(
    db: Session,
    anomaly_id: int,
    payload: AnomalyCloseRequest,
    closed_by: int,
) -> AnomalyResponse:
    anomaly = db.get(Anomaly, anomaly_id)
    if anomaly is None:
        raise AnomalyNotFound

    if anomaly.status == "CLOSED":
        raise AnomalyAlreadyClosed

    invoice = anomaly.invoice or db.get(Invoice, anomaly.invoice_id)
    suggested = _calculate_suggested_saved_amount(db, invoice)

    final_saved_amount = (
        payload.saved_amount_tl
        if payload.saved_amount_tl is not None
        else (suggested if suggested is not None else Decimal("0.00"))
    )

    anomaly.status = "CLOSED"
    anomaly.intervention_note = payload.intervention_note.strip()
    anomaly.saved_amount_tl = final_saved_amount
    anomaly.closed_at = datetime.now(timezone.utc).replace(tzinfo=None)
    anomaly.closed_by = closed_by

    db.add(anomaly)
    db.commit()
    db.refresh(anomaly)

    return _to_anomaly_response(db, anomaly)
