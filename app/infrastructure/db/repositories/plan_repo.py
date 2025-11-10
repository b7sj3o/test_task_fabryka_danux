from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, extract, case
from sqlalchemy.orm import selectinload
from datetime import datetime, date
from decimal import Decimal
from app.domain.models.plan import Plan
from app.domain.models.dictionary import Dictionary
from app.exceptions import AlreadyExistsError


class PlanRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, period: date, sum: Decimal, category_id: int) -> Plan:
        plan = Plan(period=period, sum=sum, category_id=category_id)
        self.db.add(plan)
        return plan

    async def get_by_period_and_category(self, period: date, category_id: int) -> Plan | None:
        result = await self.db.scalar(
            select(Plan)
            .where(Plan.period == period)
            .where(Plan.category_id == category_id)
            .options(selectinload(Plan.category))
        )
        return result

    async def get_by_period(self, period: date) -> list[Plan]:
        result = await self.db.scalars(
            select(Plan)
            .where(Plan.period == period)
            .options(selectinload(Plan.category))
        )
        return list(result.all())

    async def get_monthly_by_year(self, year: int) -> dict[int, dict]:
        result = await self.db.execute(
            select(
                extract("month", Plan.period).label("month"),
                func.sum(
                    case((Dictionary.name == "видача", Plan.sum), else_=0)
                ).label("issuance_plan_sum"),
                func.sum(
                    case((Dictionary.name == "збір", Plan.sum), else_=0)
                ).label("collection_plan_sum"),
            )
            .join(Dictionary, Plan.category_id == Dictionary.id)
            .where(extract("year", Plan.period) == year)
            .group_by(extract("month", Plan.period))
        )
        return {
            int(month): {
                "issuance_plan_sum": issuance_plan_sum or 0,
                "collection_plan_sum": collection_plan_sum or 0
            }
            for month, issuance_plan_sum, collection_plan_sum in result.all()
        }
