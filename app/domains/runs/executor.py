import app.domains.blocks.operations
from app.domains.blocks.operations.base import OperationError
from app.domains.blocks.operations.registry import registry as operation_registry
from app.domains.runs.enums import RunStatus
from app.domains.runs.models import WorkflowBlockRun, WorkflowRun


async def process_block(run_id: int, position: int) -> int | None:
    run = await WorkflowRun.get_or_none(id=run_id)
    if run is None:
        return None
    if run.status in (RunStatus.FAILED, RunStatus.COMPLETED):
        return None

    step = await WorkflowBlockRun.get_or_none(run_id=run_id, position=position)
    if step is None:
        run.status = RunStatus.FAILED
        run.error = f"Step at position {position} was not found"
        await run.save()
        return None

    if run.status == RunStatus.PENDING:
        run.status = RunStatus.RUNNING
        await run.save()

    if step.input_value is None:
        step.input_value = run.current_value
    step.status = RunStatus.RUNNING
    await step.save()

    try:
        handler = operation_registry.get(step.operation)
        output = handler.execute(float(step.input_value), float(step.parameter))
    except OperationError as exc:
        await _fail(run, step, str(exc))
        return None
    except Exception as exc:
        await _fail(run, step, f"Unexpected error: {exc}")
        return None

    step.output_value = output
    step.status = RunStatus.COMPLETED
    step.error = None
    await step.save()

    run.current_value = output
    next_step = (
        await WorkflowBlockRun.filter(run_id=run_id, position__gt=position).order_by("position").first()
    )
    if next_step is None:
        run.status = RunStatus.COMPLETED
        run.error = None
        await run.save()
        return None

    next_step.input_value = output
    await next_step.save()
    await run.save()
    return next_step.position


async def _fail(run: WorkflowRun, step: WorkflowBlockRun, message: str) -> None:
    step.status = RunStatus.FAILED
    step.error = message
    await step.save()
    run.status = RunStatus.FAILED
    run.error = message
    await run.save()
