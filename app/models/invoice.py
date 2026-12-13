from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.meter import Meter
    from app.models.user import User
from datetime import datetime
from decimal import Decimal
import enum
from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Integer, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class EntryMethod(str, enum.Enum):
    EXCEL = "EXCEL"
    FORM = "FORM"

class Invoice(Base):
    __tablename__ = "Invoices"
    
    __table_args__ = (
        UniqueConstraint("meter_id", "billing_period", name="UQ_Invoices_meter_period"),
    )

    invoice_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    meter_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("Meters.meter_id"), nullable=False, index=True
    )
    billing_period: Mapped[str] = mapped_column(String(7), nullable=False)  # YYYY-MM
    consumption_amount: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    total_cost_tl: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    entry_method: Mapped[str] = mapped_column(String(20), nullable=False)
    uploaded_by: Mapped[int] = mapped_column(
        Integer, ForeignKey("Users.user_id"), nullable=False, index=True
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    meter: Mapped["Meter"] = relationship("Meter")
    user: Mapped["User"] = relationship("User")