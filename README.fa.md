<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Wings">
  </picture>
  <h1>Wings</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/wingpilio/"><img alt="PyPI" src="https://img.shields.io/pypi/v/wingpilio?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/wingpilio/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/wingpilio/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

روی داده‌های حافظه کوئری بسازید و گروه‌بندی، اتصال و جست‌وجوی رکوردها را هنگام دریافت نتیجه اجرا کنید. برای ساخت ماژول بومی از سورس به ابزارهای کامپایل C نیاز دارید.

## نصب

نام بسته در PyPI برابر `wingpilio` است. در پایتون از `wings` استفاده کنید.

<div dir="ltr">

```sh
python -m pip install wingpilio
```

</div>

## نمونهٔ استفاده

شناسهٔ سفارش‌های حداقل ۵۰۰ را بگیرید و سفارش‌ها را بر اساس مشتری گروه‌بندی کنید. دو سفارش متعلق به Ada است.

<div dir="ltr">

```python
from dataclasses import dataclass

import wings


@dataclass(frozen=True)
class Order:
    id: int
    customer: str
    total: int


orders = [Order(1, "Ada", 510), Order(2, "Leo", 200), Order(3, "Ada", 700)]
large = wings.query(orders).where(lambda order: order.total >= 500)
ids = large.select(lambda order: order.id)
groups = large.group_by(lambda order: order.customer)
print(ids.to_list())
print([(group.key, len(group)) for group in groups])
```

</div>

## بسته‌های مرتبط

[`numpilio`](https://github.com/PapilioAPI/numpilio) · [`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/wingpilio/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/wingpilio/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/wingpilio/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/wingpilio/blob/main/SECURITY.md)

</div>
