from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.infrastructure.db.session import create_db
from app.api.routes import (
    auth_router,
    users_router,
    plans_router,
    performance_router
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db()
    yield
    

app = FastAPI(lifespan=lifespan)

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(users_router, tags=["users"])
app.include_router(plans_router, tags=["plans"])
app.include_router(performance_router, tags=["performance"])