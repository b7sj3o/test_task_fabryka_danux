from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, extract
from datetime import datetime
from app.domain.models.payment import Payment


class PaymentRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_sum_by_date_range(self, start_date: datetime, end_date: datetime) -> Decimal:
        result = await self.db.scalar(
            select(func.sum(Payment.sum))
            .where(Payment.payment_date.between(start_date, end_date))
        )
        return Decimal(result or 0)

    async def get_sum_by_year(self, year: int) -> Decimal:
        result = await self.db.scalar(
            select(func.sum(Payment.sum))
            .where(extract("year", Payment.payment_date) == year)
        )
        return Decimal(result or 0)

    async def get_monthly_by_year(self, year: int) -> dict[int, dict]:
        result = await self.db.execute(
            select(
                extract("month", Payment.payment_date).label("month"),
                func.count(Payment.id).label("count"),
                func.sum(Payment.sum).label("sum")
            )
            .where(extract("year", Payment.payment_date) == year)
            .group_by(extract("month", Payment.payment_date))
        )
        return {int(month): {"count": count, "sum": sum} for month, count, sum in result}

