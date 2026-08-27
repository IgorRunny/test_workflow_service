from fastapi import APIRouter, Depends, HTTPException
from fastapi_ronin.decorators import action, viewset
from pydantic import BaseModel

from app.core.deps import bind_save_workflow_service, get_start_workflow_run
from app.core.exceptions import DomainError
from app.core.viewsets import BaseModelViewSet
from app.domains.workflows.models import Workflow
from app.domains.workflows.schemas import (
    RunRequestSchema,
    RunStartedSchema,
    WorkflowCreateSchema,
    WorkflowReadSchema,
    WorkflowUpdateSchema,
)

workflows_router = APIRouter(
    prefix="/workflows",
    tags=["workflows"],
    dependencies=[Depends(bind_save_workflow_service)],
)


@viewset(workflows_router)
class WorkflowViewSet(BaseModelViewSet[Workflow]):
    model = Workflow
    create_schema = WorkflowCreateSchema
    update_schema = WorkflowUpdateSchema
    read_schema = WorkflowReadSchema

    def get_queryset(self):
        return Workflow.all().prefetch_related("steps", "steps__block")

    async def perform_save(self, obj: Workflow) -> Workflow:
        block_ids = self._extract_block_ids()
        service = self.request.state.save_workflow_service
        try:
            return await service(obj, block_ids)
        except DomainError as exc:
            raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc

    def _extract_block_ids(self) -> list[int] | None:
        data = self.state.validated_data
        if data is None:
            return None if self.action != "create" else []
        if isinstance(data, BaseModel):
            payload = data.model_dump(exclude_unset=True)
        else:
            payload = dict(data)
        if self.action == "create":
            return payload.get("block_ids", [])
        if "block_ids" in payload:
            return payload["block_ids"]
        return None

    @action(methods=["POST"], detail=True, status_code=202)
    async def run(
        self,
        item_id: int,
        payload: RunRequestSchema,
        start_run=Depends(get_start_workflow_run),
    ) -> RunStartedSchema:
        await self.get_object(item_id)
        try:
            workflow_run = await start_run(item_id, payload.input_value)
        except DomainError as exc:
            raise HTTPException(status_code=exc.status_code, detail=exc.detail) from exc
        return RunStartedSchema(id=workflow_run.id)
