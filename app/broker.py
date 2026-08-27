from taskiq import InMemoryBroker
from taskiq_redis import RedisStreamBroker
import taskiq_fastapi

from app.core.settings import settings

if settings.broker == "memory":
    broker = InMemoryBroker(await_inplace=True)
else:
    broker = RedisStreamBroker(url=settings.redis_url)

taskiq_fastapi.init(broker, "app.main:app")

from app.domains.runs.tasks import execute_block
