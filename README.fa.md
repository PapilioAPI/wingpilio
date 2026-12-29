<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Wings">
  </picture>
  <h1>Wings</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

روی داده‌های حافظه کوئری بسازید و گروه‌بندی، اتصال و جست‌وجوی رکوردها را هنگام دریافت نتیجه اجرا کنید. برای ساخت ماژول بومی از سورس به ابزارهای کامپایل C نیاز دارید.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from wings import query

assert list(query([1, 2, 3]).take(2)) == [1, 2]
```

## بسته‌های مرتبط

[`numpilio`](https://github.com/PapilioAPI/numpilio) · [`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/wingpilio/issues)
