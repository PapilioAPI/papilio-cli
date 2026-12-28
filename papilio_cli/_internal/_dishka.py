from contextvars import ContextVar
from functools import wraps
from typing import Any

from dishka import AsyncContainer
from dishka.integrations.base import wrap_injection

from .._types import Command, ScopeFactory


def bind(command: Command, scope: ScopeFactory) -> Command:
    """Prepare injection once and open a fresh scope for each invocation."""
    current = ContextVar[AsyncContainer]("command_scope")
    injected = wrap_injection(
        func=command,
        container_getter=lambda _args, _kwargs: current.get(),
        is_async=True,
    )

    @wraps(injected)
    async def execute(*args: Any, **kwargs: Any) -> object:
        async with scope() as container:
            token = current.set(container)
            try:
                result = await injected(*args, **kwargs)
                return result
            finally:
                current.reset(token)

    return execute
