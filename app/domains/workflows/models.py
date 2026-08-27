from tortoise import fields
from tortoise.exceptions import NoValuesFetched

from app.core.models import BaseModel


class Workflow(BaseModel):
    name = fields.CharField(max_length=255)
    steps: fields.ReverseRelation["WorkflowStep"]

    class Meta:
        table = "workflow"
        ordering = ["id"]

    @property
    def blocks(self):
        try:
            ordered_steps = sorted(self.steps, key=lambda step: step.position)
        except NoValuesFetched:
            return []
        return [step.block for step in ordered_steps]


class WorkflowStep(BaseModel):
    workflow = fields.ForeignKeyField("models.Workflow", related_name="steps", on_delete=fields.CASCADE)
    block = fields.ForeignKeyField("models.Block", related_name="workflow_steps", on_delete=fields.CASCADE)
    position = fields.IntField()

    class Meta:
        table = "workflow_step"
        unique_together = (("workflow", "position"),)
        ordering = ["position"]
