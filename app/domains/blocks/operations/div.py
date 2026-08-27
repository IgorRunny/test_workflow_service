from app.domains.blocks.operations.base import OperationError


class DivHandler:
    code = "div"

    def execute(self, value: float, parameter: float) -> float:
        if parameter == 0:
            raise OperationError("Division by zero is not allowed")
        return value / parameter
