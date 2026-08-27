from app.domains.blocks.operations.base import OperationError, OperationHandler


class OperationRegistry:
    def __init__(self) -> None:
        self._handlers: dict[str, OperationHandler] = {}

    def register(self, handler: OperationHandler) -> OperationHandler:
        self._handlers[handler.code] = handler
        return handler

    def get(self, code: str) -> OperationHandler:
        handler = self._handlers.get(code)
        if handler is None:
            raise OperationError(f"Unknown operation: {code}")
        return handler

    def contains(self, code: str) -> bool:
        return code in self._handlers

    def registered_codes(self) -> set[str]:
        return set(self._handlers.keys())


registry = OperationRegistry()


def register(handler: OperationHandler) -> OperationHandler:
    return registry.register(handler)


def get(code: str) -> OperationHandler:
    return registry.get(code)


def registered_codes() -> set[str]:
    return registry.registered_codes()
