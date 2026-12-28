"""Operator input and live displays on an interactive terminal."""

import sys
from contextlib import AbstractContextManager, nullcontext
from typing import TextIO, TypeVar

from rich.console import Console
from rich.progress import Progress
from rich.prompt import Confirm, Prompt
from rich.status import Status
from rich.text import Text

_Answer = TypeVar("_Answer", str, bool)


def _unattended(default: _Answer | None) -> _Answer:
    if default is None:
        raise RuntimeError(
            "Cannot prompt without an interactive terminal or a default."
        )
    return default


def _interactive(console: Console) -> bool:
    return console.is_terminal and not console.is_dumb_terminal


def _input(console: Console, stream: TextIO | None) -> TextIO | None:
    source = sys.stdin if stream is None else stream
    if _interactive(console) and source is not None and source.isatty():
        return source
    return None


def confirm(
    message: str,
    /,
    *,
    default: bool | None = None,
    console: Console | None = None,
    stream: TextIO | None = None,
) -> bool:
    """Ask with Rich, or return the explicit default when unattended."""
    target = Console(stderr=True) if console is None else console
    stdin = _input(target, stream)
    if stdin is None:
        return _unattended(default)

    label = Text(message)
    question = Confirm(label, console=target)
    if default is None:
        return question(stream=stdin)
    return question(stream=stdin, default=default)


def prompt(
    message: str,
    /,
    *,
    default: str | None = None,
    password: bool = False,
    console: Console | None = None,
    stream: TextIO | None = None,
) -> str:
    """Read text with Rich, or return the explicit default when unattended."""
    target = Console(stderr=True) if console is None else console
    stdin = _input(target, stream)
    if stdin is None:
        return _unattended(default)

    label = Text(message)
    question = Prompt(
        label, console=target, password=password, show_default=not password
    )
    if default is None:
        return question(stream=stdin)
    return question(stream=stdin, default=default)


def progress(*, console: Console | None = None, transient: bool = False) -> Progress:
    """Make a progress display without taking over stdout or stderr."""
    if console is None:
        console = Console(stderr=True)
    return Progress(
        console=console,
        transient=transient,
        disable=not _interactive(console),
        redirect_stdout=False,
        redirect_stderr=False,
    )


def status(
    message: str,
    /,
    *,
    console: Console | None = None,
) -> AbstractContextManager[Status | None]:
    """Show a native Rich spinner only on interactive terminals."""
    if console is None:
        console = Console(stderr=True)
    if not _interactive(console):
        return nullcontext()
    label = Text(message)
    return console.status(label, spinner_style="bright_cyan")
