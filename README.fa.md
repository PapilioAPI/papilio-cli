<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio CLI">
  </picture>
  <h1>Papilio CLI</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

ثبت دستورها، نمایش خروجی ترمینال و اتصال اختیاری Typer و Dishka.

برای خروجی از Terminal و برای تزریق وابستگی از ثبت دستور روی Typer استفاده کنید. نمایش راهنما و نسخه به ساختن سرویس‌های برنامه نیازی ندارد.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install .
```

## نمونه

```python
from papilio_cli import Terminal

terminal = Terminal()
terminal.json({"processed": 3, "failed": 0})
```

## امکانات اختیاری

`click`, `dishka`

نمونهٔ نصب

```sh
python -m pip install ".[click]"
```

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-cli/issues)
