from pydantic import BaseModel, ConfigDict, Field
from app.models.meter import ResourceType


class MeterCreate(BaseModel):
    building_id: int = Field(..., gt=0)
    subscriber_no: str = Field(..., min_length=1, max_length=50)
    resource_type: ResourceType


class MeterUpdate(BaseModel):
    building_id: int | None = Field(default=None, gt=0)
    subscriber_no: str | None = Field(default=None, min_length=1, max_length=50)
    resource_type: ResourceType | None = None


class MeterRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    meter_id: int
    building_id: int
    subscriber_no: str
    resource_type: ResourceType


class BulkMeterErrorItem(BaseModel):
    row: int
    subscriber_no: str | None = None
    error: str


class BulkMeterUploadResponse(BaseModel):
    total_rows: int
    created_count: int
    skipped_count: int
    created_meters: list[MeterRead]
    errors: list[BulkMeterErrorItem]
