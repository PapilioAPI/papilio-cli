"""Declare commands and connect them to a caller-owned CLI."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from inspect import iscoroutinefunction
from typing import TYPE_CHECKING, TypeVar

from ._types import Command, ErrorHandler, ScopeFactory

if TYPE_CHECKING:
    from rich_click import RichHelpConfiguration
    from typer import Typer

__all__ = ["Commands", "click_help"]

_CommandT = TypeVar("_CommandT", bound=Command)
_Error = TypeVar("_Error", bound=Exception)


class Commands:
    """Declare async commands once and register them on fresh Typer groups."""

    def __init__(self) -> None:
        self._commands: dict[str, Command] = {}
        self._handlers: dict[type[Exception], ErrorHandler] = {}

    def command(self, name: str | None = None) -> Callable[[_CommandT], _CommandT]:
        """Register an async handler, preserving its original callable."""

        def register(func: _CommandT) -> _CommandT:
            if not iscoroutinefunction(func):
                raise TypeError("Commands requires an async function.")
            key = name or func.__name__.replace("_", "-")
            if key in self._commands:
                raise ValueError(f"Duplicate command: {key}")
            self._commands[key] = func
            return func

        return register

    def error_handler(
        self, error: type[_Error]
    ) -> Callable[[Callable[[_Error], str]], Callable[[_Error], str]]:
        """Format an expected exception for stderr after the scope closes."""

        def register(handler: Callable[[_Error], str]) -> Callable[[_Error], str]:
            self._handlers[error] = handler
            return handler

        return register

    def register(
        self,
        group: Typer,
        scope: ScopeFactory,
        *,
        error_handlers: Mapping[type[Exception], ErrorHandler] | None = None,
    ) -> None:
        """Attach handlers to a Typer group using the caller's command scope."""
        try:
            from ._internal._dishka import bind
            from ._internal._typer import callback
        except ModuleNotFoundError as exc:
            if exc.name not in {"dishka", "typer"}:
                raise
            raise ModuleNotFoundError(
                "Install papilio-cli[dishka] to register async commands.",
                name=exc.name,
            ) from exc

        handlers = dict(error_handlers or {})
        handlers.update(self._handlers)
        for name, func in self._commands.items():
            execute = bind(func, scope)
            invoke = callback(execute, handlers)
            group.command(name)(invoke)


def click_help() -> RichHelpConfiguration:
    """Supply Papilio's colors without changing Rich Click's global defaults."""
    try:
        from rich_click import RichHelpConfiguration
    except ModuleNotFoundError as error:
        if error.name != "rich_click":
            raise
        raise ModuleNotFoundError(
            "Install papilio-cli[click] to use the Rich Click theme.",
            name=error.name,
        ) from error

    return RichHelpConfiguration(
        style_option="bold bright_cyan",
        style_command="bold bright_cyan",
        style_switch="bright_blue",
        style_metavar="yellow",
        style_options_panel_border="bright_blue",
        style_commands_panel_border="bright_blue",
    )
