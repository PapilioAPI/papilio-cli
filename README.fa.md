<div align="center" dir="rtl">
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
    <a href="https://github.com/PapilioAPI/papilio-cli/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-cli/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

ثبت دستورها، نمایش خروجی ترمینال و اتصال اختیاری Typer و Dishka.

برای خروجی از Terminal و برای تزریق وابستگی از ثبت دستور روی Typer استفاده کنید. نمایش راهنما و نسخه به ساختن سرویس‌های برنامه نیازی ندارد.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-cli
```

</div>

## نمونهٔ استفاده

اگر خروجی استاندارد را در فایل بریزید، فایل فقط JSON خواهد داشت. گزارش اجرای فرمان به stderr می‌رود.

<div dir="ltr">

```python
from papilio_cli import Terminal

terminal = Terminal()
terminal.message("Import complete", tone="success")
terminal.json({"processed": 3, "failed": 0})
```

</div>

## امکانات اختیاری

`click`, `dishka`

<div dir="ltr">

```sh
python -m pip install "papilio-cli[click]"
```

</div>

## بسته‌های مرتبط

[`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-cli/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-cli/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-cli/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-cli/blob/main/SECURITY.md)

</div>
