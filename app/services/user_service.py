from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.db.repositories.user_repo import UserRepository
from app.exceptions import NotFoundError


class UserService:
    def __init__(self, db: AsyncSession):
        self.repo = UserRepository(db)

    async def get_user_by_id(self, user_id: int):
        user = await self.repo.get_by_id(user_id)
        if not user:
            raise NotFoundError(f"User with id={user_id} not found")
        return user

