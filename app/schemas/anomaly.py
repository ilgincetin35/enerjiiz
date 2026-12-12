from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class AnomalyCloseRequest(BaseModel):
    intervention_note: str = Field(..., min_length=1, description="Müdahale notu")
    saved_amount_tl: Decimal | None = Field(
        default=None,
        ge=0,
        description="Kurtarılan tutar (TL); boş bırakılırsa sistem fark üzerinden öneri üretir",
    )


class AnomalyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    anomaly_id: int
    invoice_id: int
    status: str
    meter_no: str | None = None
    building_id: int | None = None
    building_name: str | None = None
    billing_period: str | None = None
    resource_type: str | None = None
    severity: str = "WARNING"
    deviation_pct: float | None = None
    z_score: float | None = None
    description: str | None = None
    intervention_note: str | None = None
    saved_amount_tl: Decimal | None = None
    suggested_saved_amount_tl: Decimal | None = None
    closed_at: datetime | None = None
    closed_by: int | None = None
    created_at: datetime


class ConsumptionPoint(BaseModel):
    billing_period: str
    consumption_amount: float
    total_cost_tl: float


class AnomalyDetail(AnomalyResponse):
    history: list[ConsumptionPoint] = Field(description="Aynı sayacın son 12 dönemi, eskiden yeniye")
