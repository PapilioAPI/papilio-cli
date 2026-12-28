<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio CLI">
  </picture>
  <h1>Papilio CLI</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

ثبت دستورها، نمایش خروجی ترمینال و اتصال اختیاری Typer و Dishka.

## نصب محلی

این نسخه در حال توسعه است. برای نصب وابستگی‌های داخلی، بسته‌های Wheel هم‌نسخه را در پوشهٔ `wheels/` کنار مخزن قرار دهید.

```sh
python -m pip install --find-links ../wheels .
```

## نمونه

```python
from papilio_cli import Terminal

terminal = Terminal()
```

## امکانات اختیاری

`click`, `dishka`
