from typing import List

from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_token
from app.domain.schemas import ClosedCreditSchema, OpenCreditSchema
from app.services.user_service import UserService
from app.services.credit_service import CreditService
from app.core.rate_limiting import limiter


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
    user_service = UserService(db)
    await user_service.get_user_by_id(user_id) # we don't need user, just check if user exists
    
    credit_service = CreditService(db)
    return await credit_service.get_user_credits(user_id)

