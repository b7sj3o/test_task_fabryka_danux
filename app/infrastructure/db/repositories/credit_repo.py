from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, extract
from sqlalchemy.orm import selectinload
from datetime import datetime
from app.domain.models.credit import Credit
from app.domain.models.payment import Payment


class CreditRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_user_id(self, user_id: int) -> list[Credit]:
        result = await self.db.scalars(
            select(Credit)
            .where(Credit.user_id == user_id)
            .options(selectinload(Credit.payments).selectinload(Payment.type))
        )
        return list(result.all())

    async def get_sum_by_date_range(self, start_date: datetime, end_date: datetime) -> Decimal:
        result = await self.db.scalar(
            select(func.sum(Credit.body))
            .where(Credit.issuance_date.between(start_date, end_date))
        )
        return Decimal(result or 0)

    async def get_sum_by_year(self, year: int) -> Decimal:
        result = await self.db.scalar(
            select(func.sum(Credit.body))
            .where(extract("year", Credit.issuance_date) == year)
        )
        return Decimal(result or 0)

    async def get_monthly_by_year(self, year: int) -> dict[int, dict]:
        result = await self.db.execute(
            select(
                extract("month", Credit.issuance_date).label("month"),
                func.count(Credit.id).label("count"),
                func.sum(Credit.body).label("sum")
            )
            .where(extract("year", Credit.issuance_date) == year)
            .group_by(extract("month", Credit.issuance_date))
        )
        return {int(month): {"count": count, "sum": sum or 0} for month, count, sum in result}

