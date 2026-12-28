<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PapilioAPI/papilio-wings/main/assets/banner-dark.svg">
    <img src="https://raw.githubusercontent.com/PapilioAPI/papilio-wings/main/assets/banner-light.svg" width="540" alt="Papilio Wings">
  </picture>
  <h1>Papilio Wings</h1>
  <p dir="auto">Typed queries, joins and prepared keys for in-memory collections.</p>
  <p>
    <a href="CHANGELOG.md"><img alt="Development version 0.1.0" src="https://img.shields.io/badge/development-0.1.0-B6573B"></a>
    <img alt="Python 3.11 through 3.14" src="https://img.shields.io/badge/python-3.11%E2%80%933.14-B6573B">
    <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-B6573B"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio on Telegram" src="https://img.shields.io/badge/Telegram-Papilio-229ED9"></a>
  </p>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

</div>

## Installation

This development version is available from source. Run the command from the repository root.

Clone [Tools](https://github.com/PapilioAPI/papilio-tools) beside Wings. Use a C11 compiler for native operations or follow the [Python-only instructions](docs/wings.md#install-from-source).

```sh
python -m pip install ../papilio-tools .
```

## Quick start

```python
import papilio_wings as wings

values = wings.query([3, 1, 2, 2])
assert values.where(lambda n: n > 1).order_by().to_list() == [2, 2, 3]
```

## Guides

| Module | Use |
| --- | --- |
| [Query](docs/wings.md) | Filter and project ordinary Python objects. |
| [Prepare](docs/wings.md) | Reuse selected keys across repeated queries. |
| [Join](docs/wings.md) | Match records and read matching pairs on demand. |
| [LINQ](docs/wings-linq.md) | Find the matching Python operator for a LINQ query. |

## License

[MIT](LICENSE)
