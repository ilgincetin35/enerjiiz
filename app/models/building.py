from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.meter import Meter
import enum

from decimal import Decimal
from sqlalchemy import CheckConstraint, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Building(Base):
    __tablename__ = "Buildings"
    
    __table_args__ = (
        CheckConstraint("building_type IN ('EGITIM', 'KUTUPHANE', 'YEMEKHANE', 'IDARI')"),
        CheckConstraint("area_sqm > 0"),
        CheckConstraint("occupant_count >= 0"),
        CheckConstraint("efficiency_score IS NULL OR (efficiency_score BETWEEN 0 AND 100)"),
    )

    building_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    building_name: Mapped[str] = mapped_column(String(150), nullable=False)
    building_type: Mapped[str] = mapped_column(String(20), nullable=False)
    area_sqm: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    occupant_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    efficiency_score: Mapped[int | None] = mapped_column(Integer, nullable=True)

    meters: Mapped[list["Meter"]] = relationship(
        "Meter", back_populates="building", cascade="all, delete-orphan"
    )

class BuildingType(str, enum.Enum):
    EGITIM = "EGITIM"
    KUTUPHANE = "KUTUPHANE"
    YEMEKHANE = "YEMEKHANE"
    IDARI = "IDARI"