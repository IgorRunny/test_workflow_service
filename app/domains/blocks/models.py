from tortoise import fields

from app.core.models import BaseModel


class Block(BaseModel):
    name = fields.CharField(max_length=255)
    operation = fields.CharField(max_length=16)
    parameter = fields.FloatField()

    class Meta:
        table = "block"
        ordering = ["id"]
