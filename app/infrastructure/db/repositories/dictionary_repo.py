from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.domain.models.dictionary import Dictionary


class DictionaryRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_name(self, name: str) -> Dictionary | None:
        result = await self.db.scalar(select(Dictionary).where(Dictionary.name == name))
        return result

    async def get_by_id(self, dictionary_id: int) -> Dictionary | None:
        result = await self.db.scalar(select(Dictionary).where(Dictionary.id == dictionary_id))
        return result

