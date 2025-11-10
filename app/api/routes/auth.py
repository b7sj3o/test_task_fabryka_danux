from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.core.security import create_token
from app.core.rate_limiting import limiter
from app.core.loggers import api_logger

router = APIRouter()


@router.post("/token")
@limiter.limit("5/hour")
async def login_for_access_token(request: Request, user_login: str, db: AsyncSession = Depends(get_db)):
    api_logger.info(f"Token request for user_login={user_login}")
    token = create_token(user_login)
    api_logger.info(f"Token generated successfully for user_login={user_login}")
    return token

