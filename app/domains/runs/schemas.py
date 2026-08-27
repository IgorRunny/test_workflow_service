from datetime import datetime

from fastapi_ronin.decorators import schema
from tortoise.contrib.pydantic import PydanticModel

from app.domains.runs.enums import RunStatus
from app.domains.runs.models import WorkflowBlockRun, WorkflowRun


@schema(WorkflowBlockRun)
class WorkflowBlockRunReadSchema(PydanticModel):
    id: int
    position: int
    block_id: int | None = None
    input_value: float | None = None
    output_value: float | None = None
    status: RunStatus
    error: str | None = None
    operation: str
    parameter: float


@schema(WorkflowRun)
class WorkflowRunReadSchema(PydanticModel):
    id: int
    workflow_id: int
    input_value: float
    current_value: float
    status: RunStatus
    error: str | None = None
    block_runs: list[WorkflowBlockRunReadSchema] = []
    created_at: datetime
    updated_at: datetime
