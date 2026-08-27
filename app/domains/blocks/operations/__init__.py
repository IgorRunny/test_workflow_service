from app.domains.blocks.operations.add import AddHandler
from app.domains.blocks.operations.base import OperationError, OperationHandler
from app.domains.blocks.operations.div import DivHandler
from app.domains.blocks.operations.mul import MulHandler
from app.domains.blocks.operations.pow import PowHandler
from app.domains.blocks.operations.registry import get, register, registered_codes, registry
from app.domains.blocks.operations.root import RootHandler
from app.domains.blocks.operations.round import RoundHandler
from app.domains.blocks.operations.sub import SubHandler

register(AddHandler())
register(SubHandler())
register(MulHandler())
register(DivHandler())
register(PowHandler())
register(RootHandler())
register(RoundHandler())

__all__ = [
    "OperationError",
    "OperationHandler",
    "get",
    "register",
    "registered_codes",
    "registry",
]
