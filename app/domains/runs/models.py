from tortoise import fields

from app.core.models import BaseModel
from app.domains.runs.enums import RunStatus


class WorkflowRun(BaseModel):
    workflow = fields.ForeignKeyField("models.Workflow", related_name="runs", on_delete=fields.CASCADE)
    input_value = fields.FloatField()
    current_value = fields.FloatField()
    status = fields.CharEnumField(RunStatus, max_length=16, default=RunStatus.PENDING)
    error = fields.TextField(null=True)

    class Meta:
        table = "workflow_run"
        ordering = ["-id"]


class WorkflowBlockRun(BaseModel):
    run = fields.ForeignKeyField("models.WorkflowRun", related_name="block_runs", on_delete=fields.CASCADE)
    block = fields.ForeignKeyField(
        "models.Block",
        related_name="block_runs",
        null=True,
        on_delete=fields.SET_NULL,
    )
    position = fields.IntField()
    input_value = fields.FloatField(null=True)
    output_value = fields.FloatField(null=True)
    status = fields.CharEnumField(RunStatus, max_length=16, default=RunStatus.PENDING)
    error = fields.TextField(null=True)
    operation = fields.CharField(max_length=16)
    parameter = fields.FloatField()

    class Meta:
        table = "workflow_block_run"
        ordering = ["position"]
        unique_together = (("run", "position"),)
