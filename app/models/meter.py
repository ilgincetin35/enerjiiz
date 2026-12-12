import enum
from sqlalchemy import CheckConstraint, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class ResourceType(str, enum.Enum):
    ELECTRICITY = "ELECTRICITY"
    WATER = "WATER"
    GAS = "GAS"

class Meter(Base):
    __tablename__ = "Meters"
    
    __table_args__ = (
        UniqueConstraint("subscriber_no", "resource_type"),
    )

    meter_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    building_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("Buildings.building_id"), nullable=False, index=True
    )
    subscriber_no: Mapped[str] = mapped_column(String(50), nullable=False)
    resource_type: Mapped[str] = mapped_column(String(15), nullable=False)

    building: Mapped["Building"] = relationship(
        "Building", back_populates="meters"
    )