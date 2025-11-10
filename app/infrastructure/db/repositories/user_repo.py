from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.domain.models.user import User


class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, user_id: int) -> User | None:
        result = await self.db.scalar(select(User).where(User.id == user_id))
        return result

    async def get_by_login(self, login: str) -> User | None:
        result = await self.db.scalar(select(User).where(User.login == login))
        return result

