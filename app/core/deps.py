from fastapi import Depends, Request

from app.domains.blocks.operations.registry import OperationRegistry
from app.domains.workflows.services import save_workflow_with_steps
from app.domains.workflows.start_run import start_workflow_run


def get_operation_registry() -> OperationRegistry:
    from app.domains.blocks.operations import registry

    return registry


def get_save_workflow_service():
    return save_workflow_with_steps


def get_start_workflow_run():
    return start_workflow_run


def bind_operation_registry(
    request: Request,
    operation_registry: OperationRegistry = Depends(get_operation_registry),
) -> OperationRegistry:
    request.state.operation_registry = operation_registry
    return operation_registry


def bind_save_workflow_service(
    request: Request,
    save_workflow_service=Depends(get_save_workflow_service),
):
    request.state.save_workflow_service = save_workflow_service
    return save_workflow_service
