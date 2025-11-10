from __future__ import annotations

from typing import List, TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String

from app.infrastructure.db.base import Base
from app.utils import ReprMixin

# if TYPE_CHECKING:
#     from app.domain.models.plan import Plan
    # from app.domain.models.payment import Payment


class Dictionary(Base, ReprMixin):
    __tablename__ = "dictionaries"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    plans: Mapped[List["Plan"]] = relationship("Plan", back_populates="category")
    payments: Mapped[List["Payment"]] = relationship("Payment", back_populates="type")
