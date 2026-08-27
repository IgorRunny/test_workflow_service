from typing import Protocol


class OperationError(Exception):
    pass


class OperationHandler(Protocol):
    code: str

    def execute(self, value: float, parameter: float) -> float:
        ...