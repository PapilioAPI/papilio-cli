from collections.abc import Callable, Coroutine
from contextlib import AbstractAsyncContextManager
from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    from dishka import AsyncContainer

Command: TypeAlias = Callable[..., Coroutine[Any, Any, object]]
ErrorHandler: TypeAlias = Callable[..., str]
ScopeFactory: TypeAlias = Callable[[], AbstractAsyncContextManager["AsyncContainer"]]
