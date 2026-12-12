from pydantic import BaseModel


class KpiOverviewResponse(BaseModel):
    total_cost_tl: float
    total_saved_amount_tl: float
    open_anomalies_count: int
    closed_anomalies_count: int


class BuildingKpiItem(BaseModel):
    building_id: int
    building_name: str
    building_type: str
    area_sqm: float
    total_cost_tl: float
    saved_amount_tl: float
    efficiency_score: int | None = None


class ResourceKpiItem(BaseModel):
    resource_type: str
    total_consumption: float
    total_cost_tl: float


class PeriodKpiItem(BaseModel):
    """Farklı birimler toplanmaz; her kaynak kendi sütunundadır."""

    billing_period: str
    total_cost_tl: float
    electricity_consumption: float
    water_consumption: float
    gas_consumption: float
    electricity_cost_tl: float
    water_cost_tl: float
    gas_cost_tl: float


class BuildingPeriodKpiItem(PeriodKpiItem):
    building_id: int
