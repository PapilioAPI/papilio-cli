<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio CLI">
  </picture>
  <h1>Papilio CLI</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Register commands, render terminal output and connect optional Typer and Dishka integrations.

Use Terminal for output. Register async commands on Typer when you need dependency injection. Help and version output open no application scope.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install .
```

## Example

```python
from papilio_cli import Terminal

terminal = Terminal()
terminal.json({"processed": 3, "failed": 0})
```

## Optional features

`click`, `dishka`

Example installation

```sh
python -m pip install ".[click]"
```

## Related packages

[`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-cli/issues)
