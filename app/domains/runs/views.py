from fastapi import APIRouter
from fastapi_ronin.decorators import viewset
from fastapi_ronin.viewsets import ReadOnlyViewSet
from fastapi_ronin.wrappers import PaginatedResponseDataWrapper, ResponseDataWrapper
from fastapi_ronin.pagination import PageNumberPagination

from app.domains.runs.models import WorkflowRun
from app.domains.runs.schemas import WorkflowRunReadSchema

runs_router = APIRouter(prefix="/runs", tags=["runs"])


@viewset(runs_router)
class WorkflowRunViewSet(ReadOnlyViewSet[WorkflowRun]):
    model = WorkflowRun
    read_schema = WorkflowRunReadSchema
    pagination = PageNumberPagination
    list_wrapper = PaginatedResponseDataWrapper
    single_wrapper = ResponseDataWrapper

    def get_queryset(self):
        return WorkflowRun.all().prefetch_related("block_runs")
