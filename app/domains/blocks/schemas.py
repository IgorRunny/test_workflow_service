from fastapi_ronin.decorators import schema

from app.core.models import BaseCreateSchema, BaseReadSchema
from app.domains.blocks.models import Block


@schema(Block)
class BlockCreateSchema(BaseCreateSchema):
    name: str
    operation: str
    parameter: float


@schema(Block)
class BlockReadSchema(BlockCreateSchema, BaseReadSchema):
    pass
