from fastapi import FastAPI
from tortoise import Tortoise
from tortoise.contrib.fastapi import register_tortoise

from app.core.settings import settings


MODELS = [
    "aerich.models",
    "app.domains.blocks.models",
    "app.domains.workflows.models",
    "app.domains.runs.models",
]

TORTOISE_ORM = {
    "connections": {"default": settings.database_url},
    "apps": {
        "models": {
            "models": MODELS,
            "default_connection": "default",
        }
    },
}


def register_database(app: FastAPI) -> None:
    register_tortoise(
        app,
        config=TORTOISE_ORM,
        generate_schemas=settings.generate_schemas,
        add_exception_handlers=True,
    )


Tortoise.init_models(MODELS, "models")
