from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.core.security import create_token
from app.core.rate_limiting import limiter

router = APIRouter()


@router.post("/token")
@limiter.limit("5/hour")
async def login_for_access_token(request: Request, user_login: str, db: AsyncSession = Depends(get_db)):
    return create_token(user_login)

