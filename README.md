<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Wings">
  </picture>
  <h1>Wings</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Build a lazy query over in-memory data. Group, join and look up records as you consume the result. Building the native module from source requires a C toolchain.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install "papilio-helpers @ git+https://github.com/PapilioAPI/papilio-helpers.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

```python
from wings import query

assert list(query([1, 2, 3]).take(2)) == [1, 2]
```

## Related packages

[`numpilio`](https://github.com/PapilioAPI/numpilio) · [`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/wingpilio/issues)
