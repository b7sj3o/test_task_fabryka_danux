from __future__ import annotations

from typing import List, TYPE_CHECKING
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import Date, String

from app.infrastructure.db.base import Base
from app.utils import ReprMixin

# if TYPE_CHECKING:
    # from app.domain.models.credit import Credit



class User(Base, ReprMixin):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    login: Mapped[str] = mapped_column(String(255), nullable=False, unique=True) # login користувача
    registration_date: Mapped[datetime] = mapped_column(Date, nullable=False) # дата реєстрації користувача

    credits: Mapped[List["Credit"]] = relationship("Credit", back_populates="user") # список кредитів користувача
