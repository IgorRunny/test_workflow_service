from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI

import app.domains.blocks.operations
from app.broker import broker
from app.core.database import register_database
from app.domains.blocks.views import blocks_router
from app.domains.runs.views import runs_router
from app.domains.workflows.views import workflows_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not broker.is_worker_process:
        await broker.startup()
    yield
    if not broker.is_worker_process:
        await broker.shutdown()


app = FastAPI(
    title="Workflow Service",
    description="Execute mathematical workflows as background tasks",
    version="0.1.0",
    lifespan=lifespan,
)

register_database(app)

api_router = APIRouter(prefix="/api")
api_router.include_router(blocks_router)
api_router.include_router(workflows_router)
api_router.include_router(runs_router)
app.include_router(api_router)
