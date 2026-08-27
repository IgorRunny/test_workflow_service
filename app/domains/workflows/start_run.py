from app.core.exceptions import DomainError, NotFoundError
from app.domains.runs.enums import RunStatus
from app.domains.runs.models import WorkflowBlockRun, WorkflowRun
from app.domains.workflows.models import Workflow, WorkflowStep


async def start_workflow_run(workflow_id: int, input_value: float) -> WorkflowRun:
    workflow = await Workflow.get_or_none(id=workflow_id)
    if workflow is None:
        raise NotFoundError("Not found")

    steps = await WorkflowStep.filter(workflow_id=workflow_id).order_by("position").prefetch_related("block")
    if not steps:
        raise DomainError("Workflow has no blocks")

    first_position = steps[0].position
    run = await WorkflowRun.create(
        workflow=workflow,
        input_value=input_value,
        current_value=input_value,
        status=RunStatus.PENDING,
    )
    for step in steps:
        await WorkflowBlockRun.create(
            run=run,
            block=step.block,
            position=step.position,
            input_value=input_value if step.position == first_position else None,
            status=RunStatus.PENDING,
            operation=step.block.operation,
            parameter=step.block.parameter,
        )

    from app.domains.runs.tasks import execute_block

    await execute_block.kiq(run.id, first_position)
    return run
