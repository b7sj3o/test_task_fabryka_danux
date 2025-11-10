from __future__ import annotations

from typing import TYPE_CHECKING
from datetime import datetime
from decimal import Decimal

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import DECIMAL, Date

from app.infrastructure.db.base import Base
from app.utils import ReprMixin

# if TYPE_CHECKING:
    # from app.domain.models.credit import Credit
    # from app.domain.models.dictionary import Dictionary

class Payment(Base, ReprMixin):
    __tablename__ = "payments"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    sum: Mapped[Decimal] = mapped_column(DECIMAL(12, 2), nullable=False)
    payment_date: Mapped[datetime] = mapped_column(Date, nullable=False)

    credit_id: Mapped[int] = mapped_column(ForeignKey("credits.id"), nullable=False)
    credit: Mapped["Credit"] = relationship("Credit", back_populates="payments")

    type_id: Mapped[int] = mapped_column(ForeignKey("dictionaries.id"), nullable=False)
    type: Mapped["Dictionary"] = relationship("Dictionary", back_populates="payments")