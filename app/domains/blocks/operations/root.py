from app.domains.blocks.operations.base import OperationError


class RootHandler:
    code = "root"

    def execute(self, value: float, parameter: float) -> float:
        if parameter == 0:
            raise OperationError("Root degree cannot be zero")
        if value < 0:
            if parameter % 2 == 0:
                raise OperationError("Cannot compute even-degree root of a negative number")
            return -((-value) ** (1 / parameter))
        return value ** (1 / parameter)
