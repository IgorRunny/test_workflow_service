from fastapi_ronin.decorators import schema
from pydantic import BaseModel, Field

from app.core.models import BaseCreateSchema, BaseReadSchema
from app.domains.blocks.schemas import BlockReadSchema
from app.domains.workflows.models import Workflow


@schema(Workflow)
class WorkflowCreateSchema(BaseCreateSchema):
    name: str
    block_ids: list[int] = Field(default_factory=list)


@schema(Workflow)
class WorkflowUpdateSchema(BaseCreateSchema):
    name: str | None = None
    block_ids: list[int] | None = None


@schema(Workflow)
class WorkflowReadSchema(BaseReadSchema):
    name: str
    blocks: list[BlockReadSchema] = Field(default_factory=list)


class RunRequestSchema(BaseModel):
    input_value: float


class RunStartedSchema(BaseModel):
    id: int
