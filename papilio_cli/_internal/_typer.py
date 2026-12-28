from asyncio import run
from collections.abc import Callable, Mapping
from functools import wraps
from typing import Any

import typer

from .._errors import resolve
from .._types import Command, ErrorHandler


def callback(
    command: Command, handlers: Mapping[type[Exception], ErrorHandler]
) -> Callable[..., object]:
    """Run after parsing and format known failures once cleanup has finished."""

    @wraps(command)
    def invoke(*args: Any, **kwargs: Any) -> object:
        try:
            invocation = command(*args, **kwargs)
            return run(invocation)
        except (typer.Exit, typer.Abort, typer.BadParameter):
            raise
        except Exception as exc:
            handler = resolve(exc, handlers)
            if handler is None:
                raise
            from ..terminal import Terminal

            message = handler(exc)
            terminal = Terminal()
            terminal.message(message, tone="error")
            raise typer.Exit(1) from None

    return invoke
