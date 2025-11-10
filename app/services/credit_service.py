from decimal import Decimal
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.db.repositories.credit_repo import CreditRepository
from app.domain.schemas.credit import ClosedCreditSchema, OpenCreditSchema
from app.domain.schemas.base import DictionariesEnum


class CreditService:
    def __init__(self, db: AsyncSession):
        self.repo = CreditRepository(db)

    async def get_user_credits(self, user_id: int) -> list[ClosedCreditSchema | OpenCreditSchema]:
        credits = await self.repo.get_by_user_id(user_id)
        
        items: list[ClosedCreditSchema | OpenCreditSchema] = []
        
        for credit in credits:
            is_closed = credit.actual_return_date is not None
            if is_closed:
                total_payments = sum((p.sum for p in credit.payments), Decimal("0"))
                items.append(
                    ClosedCreditSchema(
                        id=user_id,
                        is_credit_closed=True,
                        body=credit.body,
                        percent=credit.percent,
                        actual_return_date=credit.actual_return_date,
                        total_payments_sum=total_payments,
                    )
                )
            else:
                sum_body = Decimal("0")
                sum_percent = Decimal("0")
                for payment in credit.payments:
                    payment_type_name = payment.type.name.lower()
                    if payment_type_name == DictionariesEnum.PRINCIPAL.value:
                        sum_body += payment.sum
                    elif payment_type_name == DictionariesEnum.INTEREST.value:
                        sum_percent += payment.sum

                overdue_days = max((datetime.now(timezone.utc).date() - credit.return_date).days, 0)
                items.append(
                    OpenCreditSchema(
                        id=user_id,
                        is_credit_closed=False,
                        body=credit.body,
                        percent=credit.percent,
                        return_date=credit.return_date,
                        overdue_days=overdue_days,
                        payments_sum_body=sum_body,
                        payments_sum_percent=sum_percent,
                    )
                )
        
        return items

