from collections.abc import Mapping

from ._types import ErrorHandler


def resolve(
    error: Exception, handlers: Mapping[type[Exception], ErrorHandler]
) -> ErrorHandler | None:
    """Prefer the closest registered exception in Python's resolution order."""
    for cls in type(error).__mro__:
        handler = handlers.get(cls)
        if handler is not None:
            return handler
    return None
