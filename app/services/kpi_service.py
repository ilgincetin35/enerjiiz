from sqlalchemy import case, func
from sqlalchemy.orm import Session
from app.models.anomaly import Anomaly
from app.models.building import Building
from app.models.invoice import Invoice
from app.models.meter import Meter
from app.schemas.kpi import BuildingKpiItem, KpiOverviewResponse, ResourceKpiItem


def get_kpi_overview(db: Session, billing_period: str | None = None) -> KpiOverviewResponse:
    invoice_query = db.query(func.coalesce(func.sum(Invoice.total_cost_tl), 0))
    if billing_period:
        invoice_query = invoice_query.filter(Invoice.billing_period == billing_period)

    total_cost_tl = invoice_query.scalar()

    anomaly_query = db.query(
        func.coalesce(func.sum(Anomaly.saved_amount_tl), 0),
        func.coalesce(
            func.sum(case((func.upper(Anomaly.status) != "CLOSED", 1), else_=0)),
            0,
        ),
        func.coalesce(
            func.sum(case((func.upper(Anomaly.status) == "CLOSED", 1), else_=0)),
            0,
        ),
    )
    if billing_period:
        anomaly_query = anomaly_query.join(Invoice, Anomaly.invoice_id == Invoice.invoice_id).filter(
            Invoice.billing_period == billing_period
        )

    total_saved_amount_tl, open_count, closed_count = anomaly_query.one()

    return KpiOverviewResponse(
        total_cost_tl=float(total_cost_tl or 0),
        total_saved_amount_tl=float(total_saved_amount_tl or 0),
        open_anomalies_count=int(open_count or 0),
        closed_anomalies_count=int(closed_count or 0),
    )


def get_kpis_by_building(
    db: Session, billing_period: str | None = None
) -> list[BuildingKpiItem]:
    inv_join_cond = Invoice.meter_id == Meter.meter_id
    if billing_period:
        inv_join_cond = inv_join_cond & (Invoice.billing_period == billing_period)

    rows = (
        db.query(
            Building.building_id,
            Building.building_name,
            Building.building_type,
            Building.area_sqm,
            Building.efficiency_score,
            func.coalesce(func.sum(Invoice.total_cost_tl), 0).label("total_cost_tl"),
            func.coalesce(func.sum(Anomaly.saved_amount_tl), 0).label("saved_amount_tl"),
        )
        .outerjoin(Meter, Meter.building_id == Building.building_id)
        .outerjoin(Invoice, inv_join_cond)
        .outerjoin(Anomaly, Anomaly.invoice_id == Invoice.invoice_id)
        .group_by(
            Building.building_id,
            Building.building_name,
            Building.building_type,
            Building.area_sqm,
            Building.efficiency_score,
        )
        .order_by(Building.building_id.asc())
        .all()
    )

    return [
        BuildingKpiItem(
            building_id=row.building_id,
            building_name=row.building_name,
            building_type=getattr(row.building_type, "value", row.building_type),
            area_sqm=float(row.area_sqm),
            total_cost_tl=float(row.total_cost_tl or 0),
            saved_amount_tl=float(row.saved_amount_tl or 0),
            efficiency_score=row.efficiency_score,
        )
        for row in rows
    ]


def get_kpis_by_resource(
    db: Session, billing_period: str | None = None
) -> list[ResourceKpiItem]:
    query = (
        db.query(
            Meter.resource_type,
            func.coalesce(func.sum(Invoice.consumption_amount), 0).label("total_consumption"),
            func.coalesce(func.sum(Invoice.total_cost_tl), 0).label("total_cost_tl"),
        )
        .join(Invoice, Invoice.meter_id == Meter.meter_id)
    )
    if billing_period:
        query = query.filter(Invoice.billing_period == billing_period)

    rows = (
        query.group_by(Meter.resource_type)
        .order_by(Meter.resource_type.asc())
        .all()
    )

    return [
        ResourceKpiItem(
            resource_type=row.resource_type,
            total_consumption=float(row.total_consumption or 0),
            total_cost_tl=float(row.total_cost_tl or 0),
        )
        for row in rows
    ]


def _resource_columns():
    """Kaynak bazlı tüketim ve tutar sütunları (farklı birimler birbirine toplanmaz)."""
    return [
        func.coalesce(func.sum(case((Meter.resource_type == resource, column), else_=0)), 0).label(
            f"{resource.lower()}_{suffix}"
        )
        for column, suffix in ((Invoice.consumption_amount, "consumption"), (Invoice.total_cost_tl, "cost_tl"))
        for resource in ("ELECTRICITY", "WATER", "GAS")
    ]


def _period_item(row) -> dict:
    values = row._asdict()
    values.pop("building_id", None)
    return {k: v if k == "billing_period" else float(v or 0) for k, v in values.items()}


def get_kpis_by_period(db: Session) -> list[dict]:
    rows = (
        db.query(
            Invoice.billing_period,
            func.coalesce(func.sum(Invoice.total_cost_tl), 0).label("total_cost_tl"),
            *_resource_columns(),
        )
        .join(Meter, Meter.meter_id == Invoice.meter_id)
        .group_by(Invoice.billing_period)
        .order_by(Invoice.billing_period.asc())
        .all()
    )
    return [_period_item(r) for r in rows]


def get_kpis_by_building_period(db: Session) -> list[dict]:
    """Her bina ve dönem için gider ile kaynak bazlı tüketim (ısı haritası, bina detayı)."""
    rows = (
        db.query(
            Meter.building_id,
            Invoice.billing_period,
            func.coalesce(func.sum(Invoice.total_cost_tl), 0).label("total_cost_tl"),
            *_resource_columns(),
        )
        .join(Invoice, Invoice.meter_id == Meter.meter_id)
        .group_by(Meter.building_id, Invoice.billing_period)
        .order_by(Meter.building_id.asc(), Invoice.billing_period.asc())
        .all()
    )
    return [{"building_id": r.building_id, **_period_item(r)} for r in rows]
