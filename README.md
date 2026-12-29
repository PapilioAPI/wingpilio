<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Wings">
  </picture>
  <h1>Wings</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/wingpilio/"><img alt="PyPI" src="https://img.shields.io/pypi/v/wingpilio?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/wingpilio/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/wingpilio/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/wingpilio/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Build a lazy query over in-memory data. Group, join and look up records as you consume the result. Building the native module from source requires a C toolchain.

## Installation

Install `wingpilio` from PyPI. The Python import remains `wings`.

```sh
python -m pip install wingpilio
```

## Quickstart

Filter orders of at least 500, project their IDs and group them by customer. Ada has two matching orders.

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

## Related packages

[`numpilio`](https://github.com/PapilioAPI/numpilio) · [`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/wingpilio/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/wingpilio/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/wingpilio/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/wingpilio/blob/main/SECURITY.md)
