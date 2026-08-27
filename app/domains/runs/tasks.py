from app.broker import broker
from app.domains.runs.executor import process_block


@broker.task
async def execute_block(run_id: int, position: int) -> None:
    next_position = await process_block(run_id, position)
    if next_position is not None:
        await execute_block.kiq(run_id, next_position)
