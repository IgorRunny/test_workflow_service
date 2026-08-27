from fastapi import APIRouter, Depends, HTTPException
from fastapi_ronin.decorators import viewset

from app.core.deps import bind_operation_registry
from app.core.viewsets import BaseModelViewSet
from app.domains.blocks.models import Block
from app.domains.blocks.schemas import BlockCreateSchema, BlockReadSchema
from app.domains.workflows.services import delete_block_and_compact_steps

blocks_router = APIRouter(
    prefix="/blocks",
    tags=["blocks"],
    dependencies=[Depends(bind_operation_registry)],
)


@viewset(blocks_router)
class BlockViewSet(BaseModelViewSet[Block]):
    model = Block
    create_schema = BlockCreateSchema
    update_schema = BlockCreateSchema
    read_schema = BlockReadSchema

    async def validate_data(self, data):
        operation = getattr(data, "operation", None)
        if operation is not None:
            registry = self.request.state.operation_registry
            if not registry.contains(operation):
                raise HTTPException(status_code=400, detail=f"Unknown operation: {operation}")
        return data

    async def perform_destroy(self, obj: Block) -> None:
        await delete_block_and_compact_steps(obj)
