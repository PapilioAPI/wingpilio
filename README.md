<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Wings">
  </picture>
  <h1>Wings</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Compose lazy in-memory queries, prepare keys and run native grouping, joins and lookups.

Compose lazy operations and consume them when the result is needed. A source build of the native code requires a C toolchain.

## Install from source

Development build • Python >=3.11. Run in a virtual environment from the repository root.

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

```python
from wings import query

assert list(query([1, 2, 3]).take(2)) == [1, 2]
```

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/wingpilio/issues)
