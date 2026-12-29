<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio CLI">
  </picture>
  <h1>Papilio CLI</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-cli/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-cli/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-cli?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-cli/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-cli/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-cli/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Register commands, render terminal output and connect optional Typer and Dishka integrations.

Use Terminal for output. Register async commands on Typer when you need dependency injection. Help and version output open no application scope.

## Installation

```sh
python -m pip install papilio-cli
```

## Quickstart

Redirect stdout to a file. The result remains valid JSON while diagnostics go to stderr.

```python
from papilio_cli import Terminal

terminal = Terminal()
terminal.message("Import complete", tone="success")
terminal.json({"processed": 3, "failed": 0})
```

## Optional features

`click`, `dishka`

```sh
python -m pip install "papilio-cli[click]"
```

## Related packages

[`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-cli/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-cli/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-cli/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-cli/blob/main/SECURITY.md)
