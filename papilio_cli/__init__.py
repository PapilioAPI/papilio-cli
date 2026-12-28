"""Shared Rich terminal presentation for Papilio."""

from typing import TYPE_CHECKING

from ._internal._exports import __getattr__ as __getattr__

if TYPE_CHECKING:
    from .banner import show_banner as show_banner
    from .logs import log_handler as log_handler
    from .terminal import Terminal as Terminal

__all__ = ["Terminal", "log_handler", "show_banner"]
