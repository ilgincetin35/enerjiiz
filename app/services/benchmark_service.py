"""Verimlilik puanlarını veritabanındaki faturalardan hesaplayıp Buildings tablosuna yazar.

Hesap kuralları benchmarking.py içindedir; bu modül yalnızca veriyi okur ve sonucu kaydeder.
"""

from collections import defaultdict

from sqlalchemy.orm import Session

from app.models.building import Building
from app.models.invoice import Invoice
from app.models.meter import Meter
from app.services.benchmarking import PERIOD_MONTHS, BuildingResourceInput, calculate_benchmarks


def refresh_efficiency_scores(db: Session) -> int:
    """Tüm binaların efficiency_score değerini yeniler, puanlanan bina sayısını döndürür."""
    db.flush()
    buildings = db.query(Building).all()
    periods = [
        row[0]
        for row in db.query(Invoice.billing_period)
        .distinct()
        .order_by(Invoice.billing_period.desc())
        .limit(PERIOD_MONTHS)
    ]

    # (building_id, resource_type) -> {dönem: tüketim}; aynı türden birden çok sayaç toplanır.
    consumption: dict[tuple[int, str], dict[str, float]] = defaultdict(lambda: defaultdict(float))
    costs: dict[str, float] = defaultdict(float)
    rows = (
        db.query(
            Meter.building_id,
            Meter.resource_type,
            Invoice.billing_period,
            Invoice.consumption_amount,
            Invoice.total_cost_tl,
        )
        .join(Invoice, Invoice.meter_id == Meter.meter_id)
        .filter(Invoice.billing_period.in_(periods))
    )
    for building_id, resource_type, period, amount, cost in rows:
        consumption[(building_id, resource_type)][period] += float(amount)
        costs[resource_type] += float(cost)

    by_id = {b.building_id: b for b in buildings}
    inputs = [
        BuildingResourceInput(
            building_id=building_id,
            building_type=str(getattr(by_id[building_id].building_type, "value", by_id[building_id].building_type)),
            resource_type=resource_type,
            area_sqm=float(by_id[building_id].area_sqm),
            occupant_count=by_id[building_id].occupant_count,
            monthly_consumption=[monthly[p] for p in sorted(monthly)],
        )
        for (building_id, resource_type), monthly in consumption.items()
        if building_id in by_id
    ]

    scores = {b.building_id: b.efficiency_score for b in calculate_benchmarks(inputs, costs)}
    for building in buildings:
        building.efficiency_score = scores.get(building.building_id)
    db.commit()
    return sum(score is not None for score in scores.values())
