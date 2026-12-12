from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field
from app.models.building import BuildingType


class BuildingCreate(BaseModel):
    building_name: str = Field(..., min_length=1, max_length=150)
    building_type: BuildingType
    area_sqm: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
    occupant_count: int = Field(default=0, ge=0)


class BuildingUpdate(BaseModel):
    building_name: str | None = Field(default=None, min_length=1, max_length=150)
    building_type: BuildingType | None = None
    area_sqm: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    occupant_count: int | None = Field(default=None, ge=0)


class BuildingRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    building_id: int
    building_name: str
    building_type: BuildingType
    area_sqm: Decimal
    occupant_count: int
    efficiency_score: int | None = None
