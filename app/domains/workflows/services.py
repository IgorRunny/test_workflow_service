from tortoise.transactions import in_transaction

from app.core.exceptions import DomainError
from app.domains.blocks.models import Block
from app.domains.workflows.models import Workflow, WorkflowStep


async def compact_workflow_steps(workflow_id: int) -> None:
    steps = await WorkflowStep.filter(workflow_id=workflow_id).order_by("position")
    for offset, step in enumerate(steps):
        if step.position != -(offset + 1):
            step.position = -(offset + 1)
            await step.save()
    for index, step in enumerate(steps):
        if step.position != index:
            step.position = index
            await step.save()


async def delete_block_and_compact_steps(block: Block) -> None:
    async with in_transaction():
        workflow_ids = set(
            await WorkflowStep.filter(block_id=block.id).values_list("workflow_id", flat=True)
        )
        await block.delete()
        for workflow_id in workflow_ids:
            await compact_workflow_steps(workflow_id)


async def sync_workflow_steps(workflow: Workflow, block_ids: list[int]) -> None:
    if block_ids:
        found = {block.id: block for block in await Block.filter(id__in=block_ids)}
        missing = [block_id for block_id in block_ids if block_id not in found]
        if missing:
            raise DomainError(f"Blocks not found: {missing}")

    await WorkflowStep.filter(workflow_id=workflow.id).delete()
    for position, block_id in enumerate(block_ids):
        await WorkflowStep.create(workflow=workflow, block_id=block_id, position=position)
    await compact_workflow_steps(workflow.id)


async def save_workflow_with_steps(workflow: Workflow, block_ids: list[int] | None) -> Workflow:
    async with in_transaction():
        await workflow.save()
        if block_ids is not None:
            await sync_workflow_steps(workflow, block_ids)
    await workflow.fetch_related("steps__block")
    return workflow
