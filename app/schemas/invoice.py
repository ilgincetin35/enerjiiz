import re
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator


def validate_period(value: str) -> str:
    value = value.strip()
    if not re.fullmatch(r"20\d{2}-(0[1-9]|1[0-2])", value):
        raise ValueError("YYYY-AA biçiminde olmalıdır (ör. 2026-11)")
    if value > date.today().strftime("%Y-%m"):
        raise ValueError("gelecekteki bir dönem olamaz")
    return value


class InvoiceCreate(BaseModel):
    meter_id: int = Field(gt=0, description="Faturanın ait olduğu sayaç", examples=[1])
    billing_period: str = Field(description="Fatura dönemi (YYYY-MM)", examples=["2026-11"])
    consumption_amount: Decimal = Field(ge=0, description="Sayacın biriminde tüketim (kWh veya m³)", examples=[8450.5])
    total_cost_tl: Decimal = Field(ge=0, description="Vergiler dahil toplam tutar (TL)", examples=[28309.18])

    _period = field_validator("billing_period")(validate_period)


class InvoicePreviewRequest(BaseModel):
    meter_id: int = Field(gt=0)
    billing_period: str
    consumption_amount: Decimal = Field(ge=0)

    _period = field_validator("billing_period")(validate_period)


class InvoicePreview(BaseModel):
    level: str = Field(description="NORMAL, WARNING, CRITICAL veya INSUFFICIENT_DATA")
    average_consumption: float | None = Field(description="Önceki en fazla 6 dönemin ortalaması")
    deviation_pct: float | None
    z_score: float | None
    compared_periods: int


class InvoiceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    invoice_id: int
    meter_id: int
    billing_period: str
    consumption_amount: Decimal
    total_cost_tl: Decimal
    entry_method: str
    uploaded_by: int
    created_at: datetime


class InvoiceCreated(InvoiceRead):
    anomaly_level: str = Field(description="Otomatik analiz sonucu")


class InvoiceListItem(BaseModel):
    invoice_id: int
    billing_period: str
    building_id: int
    building_name: str
    meter_id: int
    subscriber_no: str
    resource_type: str
    consumption_amount: float
    total_cost_tl: float
    entry_method: str


class InvoicePage(BaseModel):
    total: int
    items: list[InvoiceListItem]


class UploadRowError(BaseModel):
    row: int = Field(description="Dosyadaki satır numarası")
    reason: str


class UploadSummary(BaseModel):
    total_rows: int
    inserted_count: int
    skipped_count: int
    anomalies_detected: int
    errors: list[UploadRowError]
