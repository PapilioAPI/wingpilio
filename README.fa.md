<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Wings">
  </picture>
  <h1>Wings</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

کوئری‌های تنبل روی داده‌های حافظه، آماده‌سازی کلیدها و اجرای بومی گروه‌بندی و اتصال.

عملیات را به‌شکل تنبل ترکیب کنید و نتیجه را در زمان نیاز بخوانید. ساخت بخش بومی از سورس به کامپایلر C نیاز دارد.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from wings import query

assert list(query([1, 2, 3]).take(2)) == [1, 2]
```

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/wingpilio/issues)
