from datetime import datetime
from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.db.repositories.plan_repo import PlanRepository
from app.infrastructure.db.repositories.credit_repo import CreditRepository
from app.infrastructure.db.repositories.payment_repo import PaymentRepository
from app.domain.schemas.performance import PlanPerformanceSchema, YearPerformanceSchema
from app.domain.schemas.base import DictionariesEnum


class PerformanceService:
    def __init__(self, db: AsyncSession):
        self.plan_repo = PlanRepository(db)
        self.credit_repo = CreditRepository(db)
        self.payment_repo = PaymentRepository(db)

    async def get_plans_performance(self, date: datetime) -> list[PlanPerformanceSchema]:
        start_month = date.replace(day=1)
        plans = await self.plan_repo.get_by_period(start_month.date())

        plans_response = []

        for plan in plans:
            if plan.category.name == DictionariesEnum.ISSUANCE.value:
                fact_sum = await self.credit_repo.get_sum_by_date_range(start_month, date)
            elif plan.category.name == DictionariesEnum.COLLECTION.value:
                fact_sum = await self.payment_repo.get_sum_by_date_range(start_month, date)
            else:
                fact_sum = 0

            completion_rate = round((Decimal(str(fact_sum)) / plan.sum) * 100, 2)

            plans_response.append(
                PlanPerformanceSchema(
                    period=plan.period,
                    category=plan.category,
                    sum=plan.sum,
                    fact_sum=Decimal(str(fact_sum)),
                    completion_rate=completion_rate
                )
            )

        return plans_response

    async def get_year_performance(self, year: int) -> list[YearPerformanceSchema]:
        issuance_yearly_sum = await self.credit_repo.get_sum_by_year(year)
        collection_yearly_sum = await self.payment_repo.get_sum_by_year(year)

        credits_by_month = await self.credit_repo.get_monthly_by_year(year)
        payments_by_month = await self.payment_repo.get_monthly_by_year(year)
        plans = await self.plan_repo.get_monthly_by_year(year)

        result = []
        for month in range(1, 13):
            credit = credits_by_month.get(month, {"count": 0, "sum": 0})
            payment = payments_by_month.get(month, {"count": 0, "sum": 0})
            plan = plans.get(month, {"issuance_plan_sum": 0, "collection_plan_sum": 0})

            issuance_plan_sum = plan.get("issuance_plan_sum", 0) or 0
            collection_plan_sum = plan.get("collection_plan_sum", 0) or 0

            issuance_fact_sum = credit.get("sum", 0) or 0
            collection_fact_sum = payment.get("sum", 0) or 0

            result.append(
                YearPerformanceSchema(
                    period=datetime(year, month, 1),
                    issuance_amount=credit.get("count", 0),
                    issuance_plan_sum=Decimal(str(issuance_plan_sum)),
                    issuance_fact_sum=Decimal(str(issuance_fact_sum)),
                    issuance_completion_rate=round(
                        (issuance_fact_sum / issuance_plan_sum) * 100, 2
                    ) if issuance_plan_sum else 0,
                    payments_amount=payment.get("count", 0),
                    collection_plan_sum=Decimal(str(collection_plan_sum)),
                    collection_fact_sum=Decimal(str(collection_fact_sum)),
                    collection_completion_rate=round(
                        (collection_fact_sum / collection_plan_sum) * 100, 2
                    ) if collection_plan_sum else 0,
                    issuance_monthly_rate=round(
                        (issuance_fact_sum / issuance_yearly_sum) * 100, 2
                    ) if issuance_yearly_sum else 0,
                    payments_monthly_rate=round(
                        (collection_fact_sum / collection_yearly_sum) * 100, 2
                    ) if collection_yearly_sum else 0,
                )
            )

        return result

