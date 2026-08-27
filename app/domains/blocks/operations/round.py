from app.domains.blocks.operations.base import OperationError


class RoundHandler:
    code = "round"

    def execute(self, value: float, parameter: float) -> float:
        if parameter < 0:
            raise OperationError("Number of decimal places cannot be negative")
        places = int(parameter)
        return round(value, places)
