<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio CLI">
  </picture>
  <h1>Papilio CLI</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Register commands, render terminal output and connect optional Typer and Dishka integrations.

## Local installation

Development checkout · Python >=3.11. Place the matching Papilio wheels in a sibling `wheels/` directory when installing local dependencies.

```sh
python -m pip install --find-links ../wheels .
```

## Example

```python
from papilio_cli import Terminal

terminal = Terminal()
```

[More examples](docs/examples.md)

## Optional features

`click`, `dishka`
