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
    # from app.domain.models.dictionary import Dictionary


class Plan(Base, ReprMixin):
    __tablename__ = "plans"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    period: Mapped[datetime] = mapped_column(Date, nullable=False)
    sum: Mapped[Decimal] = mapped_column(DECIMAL(12, 2), nullable=False)

    category_id: Mapped[int] = mapped_column(ForeignKey("dictionaries.id"), nullable=False)
    category: Mapped["Dictionary"] = relationship("Dictionary", back_populates="plans")