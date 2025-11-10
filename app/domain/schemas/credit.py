from datetime import datetime
from decimal import Decimal

from .base import BaseSchema


class BaseCreditSchema(BaseSchema):
    id: int
    is_credit_closed: bool
    body: Decimal
    percent: Decimal


class ClosedCreditSchema(BaseCreditSchema):
    actual_return_date: datetime
    total_payments_sum: Decimal


class OpenCreditSchema(BaseCreditSchema):
    return_date: datetime
    overdue_days: int
    payments_sum_body: Decimal
    payments_sum_percent: Decimal

