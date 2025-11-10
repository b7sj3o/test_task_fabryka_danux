from datetime import datetime
from decimal import Decimal
from .base import BaseSchema
from .dictionary import DictionarySchema

class PlanPerformanceSchema(BaseSchema):
    period: datetime
    category: DictionarySchema
    sum: Decimal
    fact_sum: Decimal
    completion_rate: float # % виконання плану


class YearPerformanceSchema(BaseSchema):
    period: datetime  # місяць та рік
    issuance_amount: int
    issuance_plan_sum: Decimal
    issuance_fact_sum: Decimal
    issuance_completion_rate: float
    payments_amount: int
    collection_plan_sum: Decimal
    collection_fact_sum: Decimal
    collection_completion_rate: float
    issuance_monthly_rate: float  # % суми видач за місяць від суми видач за рік
    payments_monthly_rate: float  # % суми платежів за місяць від суми платежів за рік