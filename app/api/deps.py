from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.db.session import async_session
from app.core.security import verify_token

async def get_db() -> AsyncSession:
    async with async_session() as session:
        yield session

get_token = verify_token # alias
