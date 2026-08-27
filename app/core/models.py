from datetime import datetime

from tortoise import fields
from tortoise.contrib.pydantic import PydanticModel
from tortoise.models import Model


class BaseModel(Model):
    id = fields.IntField(primary_key=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    class Meta:
        abstract = True


class BaseCreateSchema(PydanticModel):
    pass


class BaseReadSchema(PydanticModel):
    id: int
    created_at: datetime
    updated_at: datetime
