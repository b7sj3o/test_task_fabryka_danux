from __future__ import annotations

from typing import List, TYPE_CHECKING
from datetime import datetime
from decimal import Decimal

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import DECIMAL, Date

from app.infrastructure.db.base import Base
from app.utils import ReprMixin

# if TYPE_CHECKING:
    # from app.domain.models.user import User
    # from app.domain.models.payment import Payment


class Credit(Base, ReprMixin):
    __tablename__ = "credits"
    
    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    user: Mapped["User"] = relationship("User", back_populates="credits")
    
    issuance_date: Mapped[datetime] = mapped_column(Date, nullable=False) # дата видачі кредиту
    return_date: Mapped[datetime] = mapped_column(Date, nullable=False) # дата погашення кредиту
    actual_return_date: Mapped[datetime] = mapped_column(Date, nullable=True) # дата фактичного погашення кредиту
    body: Mapped[Decimal] = mapped_column(DECIMAL(12, 2), nullable=False) # сума видачі
    percent: Mapped[Decimal] = mapped_column(DECIMAL(6, 1), nullable=False) # нараховані відсотки

    payments: Mapped[List["Payment"]] = relationship("Payment", back_populates="credit")