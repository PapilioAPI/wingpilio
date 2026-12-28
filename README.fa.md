<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PapilioAPI/papilio-wings/main/assets/banner-dark.svg">
    <img src="https://raw.githubusercontent.com/PapilioAPI/papilio-wings/main/assets/banner-light.svg" width="540" alt="Papilio Wings">
  </picture>
  <h1>Papilio Wings</h1>
  <p dir="auto">پرس‌وجو، ترکیب مجموعه‌ها و آماده‌سازی کلیدها برای داده‌های درون حافظه</p>
  <p>
    <a href="CHANGELOG.md"><img alt="Development version 0.1.0" src="https://img.shields.io/badge/development-0.1.0-B6573B"></a>
    <img alt="Python 3.11 through 3.14" src="https://img.shields.io/badge/python-3.11%E2%80%933.14-B6573B">
    <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-B6573B"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio on Telegram" src="https://img.shields.io/badge/Telegram-Papilio-229ED9"></a>
  </p>

[English](README.md) · [راهنما](docs/README.md) · [تغییرات](CHANGELOG.md) · [مشارکت](CONTRIBUTING.md)

</div>

<div dir="rtl">

## نصب

این نسخه در حال توسعه است. برای نصب از روی کد، دستور زیر را در ریشهٔ مخزن اجرا کنید.

مخزن [Tools](https://github.com/PapilioAPI/papilio-tools) را کنار Wings قرار دهید. برای ساخت افزونه به کامپایلر C11 نیاز دارید. [روش نصب فقط با پایتون](docs/wings.md#install-from-source) هم در راهنما آمده است.

```sh
python -m pip install ../papilio-tools .
```

## شروع سریع

```python
import papilio_wings as wings

values = wings.query([3, 1, 2, 2])
assert values.where(lambda n: n > 1).order_by().to_list() == [2, 2, 3]
```

## راهنماها

| بخش | کاربرد |
| --- | --- |
| [Query](docs/wings.md) | پالایش و تبدیل اشیای پایتون |
| [Prepare](docs/wings.md) | استفادهٔ مجدد از کلیدهای محاسبه‌شده در پرس‌وجوها |
| [Join](docs/wings.md) | اتصال رکوردها و خواندن تدریجی نتیجه از هستهٔ C |
| [LINQ](docs/wings-linq.md) | یافتن معادل پایتونی عملگرهای LINQ |

## مجوز

[MIT](LICENSE)

</div>
