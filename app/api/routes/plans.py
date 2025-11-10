from fastapi import APIRouter, Depends, File, UploadFile, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_token
from app.services.plan_service import PlanService
from app.core.rate_limiting import limiter
from app.core.loggers import api_logger

router = APIRouter()


@router.post("/plans_insert", dependencies=[Depends(get_token)])
@limiter.limit("100/hour")
async def plans_insert(
    request: Request,
    plans_file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
):
    api_logger.info(f"Processing plans file upload: {plans_file.filename}")
    file_bytes = await plans_file.read()
    plan_service = PlanService(db)
    result = await plan_service.insert_from_file(file_bytes)
    api_logger.info("Plans file processed successfully")
    return result

