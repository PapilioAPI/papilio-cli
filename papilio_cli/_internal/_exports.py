def __getattr__(name: str) -> object:
    # Keep command discovery, --help and --version independent of Rich.
    if name == "Terminal":
        from ..terminal import Terminal

        return Terminal
    if name == "log_handler":
        from ..logs import log_handler

        return log_handler
    if name == "show_banner":
        from ..banner import show_banner

        return show_banner
    raise AttributeError(f"module 'papilio_cli' has no attribute {name!r}")
