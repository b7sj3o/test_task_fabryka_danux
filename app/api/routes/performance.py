from typing import List
from datetime import datetime

from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_token
from app.domain.schemas.performance import PlanPerformanceSchema, YearPerformanceSchema
from app.services.performance_service import PerformanceService
from app.core.rate_limiting import limiter


router = APIRouter()


@router.get("/plans_performance", response_model=List[PlanPerformanceSchema], dependencies=[Depends(get_token)])
@limiter.limit("100/hour")
async def plans_performance(
    request: Request,
    date: datetime,
    db: AsyncSession = Depends(get_db),
    
):
    performance_service = PerformanceService(db)
    return await performance_service.get_plans_performance(date)


@router.get("/year_performance", response_model=List[YearPerformanceSchema], dependencies=[Depends(get_token)])
@limiter.limit("100/hour")
async def year_performance(
    request: Request,
    year: int = Query(..., ge=1, le=9999),
    db: AsyncSession = Depends(get_db)
):
    performance_service = PerformanceService(db)
    return await performance_service.get_year_performance(year)

