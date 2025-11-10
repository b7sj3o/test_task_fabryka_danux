from io import BytesIO
from decimal import Decimal, InvalidOperation
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from openpyxl import load_workbook

from app.infrastructure.db.repositories.plan_repo import PlanRepository
from app.infrastructure.db.repositories.dictionary_repo import DictionaryRepository
from app.domain.schemas.base import DictionariesEnum
from app.exceptions import ValidationError, NotFoundError, AlreadyExistsError
from app.core.loggers import api_logger


class PlanService:
    def __init__(self, db: AsyncSession):
        self.repo = PlanRepository(db)
        self.dict_repo = DictionaryRepository(db)

    async def insert_from_file(self, file_bytes: bytes):
        wb = load_workbook(BytesIO(file_bytes))
        sheet = wb.active
        
        plans_count = 0
        for row in sheet.iter_rows(max_col=3):
            period_raw = row[0].value
            category = row[1].value
            sum_raw = row[2].value

            try:
                period = datetime.strptime(str(period_raw), "%d.%m.%Y").date()
            except (ValueError, TypeError) as e:
                api_logger.warning(f"Invalid date format in plans file: {period_raw}")
                raise ValidationError(detail=f"Invalid date format or date itself '{period_raw}'. Expected DD.MM.YYYY")

            if period.day != 1:
                api_logger.warning(f"Invalid period day in plans file: {period}")
                raise ValidationError(detail="Period must be the first day of the month")

            try:
                sum = Decimal(str(sum_raw))
            except (ValueError, TypeError, InvalidOperation) as e:
                api_logger.warning(f"Invalid sum value in plans file: {sum_raw}")
                raise ValidationError(detail=f"Sum must be a valid number, got '{sum_raw}'")

            if sum < 0:
                api_logger.warning(f"Negative sum value in plans file: {sum}")
                raise ValidationError(detail="Sum must be >= 0")

            if category not in [DictionariesEnum.ISSUANCE.value, DictionariesEnum.COLLECTION.value]:
                api_logger.warning(f"Invalid category in plans file: {category}")
                raise ValidationError(
                    detail=f"Category must be {DictionariesEnum.ISSUANCE.value} or {DictionariesEnum.COLLECTION.value}"
                )

            category_dict = await self.dict_repo.get_by_name(category)
            if not category_dict:
                api_logger.warning(f"Category not found: {category}")
                raise NotFoundError(detail=f"Category with name={category} not found")

            existing_plan = await self.repo.get_by_period_and_category(period, category_dict.id)
            if existing_plan:
                api_logger.warning(f"Plan already exists: period={period}, category={category}")
                raise AlreadyExistsError(
                    detail=f"Plan with period={period} and category={category} already exists"
                )

            await self.repo.create(period, sum, category_dict.id)
            plans_count += 1

        await self.repo.db.commit()
        api_logger.info(f"Inserted {plans_count} plans from file")
        return {"message": "Plans inserted successfully"}

    async def get_plans_by_period(self, period: datetime):
        start_month = period.replace(day=1)
        return await self.repo.get_by_period(start_month.date())
