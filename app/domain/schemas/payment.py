from datetime import datetime
from decimal import Decimal

from .base import BaseSchema


class PaymentSchema(BaseSchema):
    id: int
    sum: Decimal
    payment_date: datetime | None = None
    credit_id: int
    type_id: int

