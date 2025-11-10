from datetime import datetime
from decimal import Decimal

from .base import BaseSchema
from .dictionary import DictionarySchema


class PlanSchema(BaseSchema):
    id: int
    period: int
    sum: Decimal
    category_id: int
