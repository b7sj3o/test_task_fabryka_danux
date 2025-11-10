from typing import List

from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_token
from app.domain.schemas import ClosedCreditSchema, OpenCreditSchema
from app.services.user_service import UserService
from app.services.credit_service import CreditService
from app.core.rate_limiting import limiter
from app.core.loggers import api_logger


router = APIRouter()


@router.get("/user_credits/{user_id}", 
    response_model=List[ClosedCreditSchema | OpenCreditSchema], 
    dependencies=[Depends(get_token)]
)
@limiter.limit("100/hour")
async def get_user_credits(
    request: Request,
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    api_logger.info(f"Getting credits for user_id={user_id}")
    user_service = UserService(db)
    await user_service.get_user_by_id(user_id)
    
    credit_service = CreditService(db)
    result = await credit_service.get_user_credits(user_id)
    api_logger.info(f"Retrieved {len(result)} credits for user_id={user_id}")
    return result

