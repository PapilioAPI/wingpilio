# Contributing to Wings

Work in an isolated Python environment (>=3.11). Read [the package boundaries](ARCHITECTURE.md) before changing public behavior. Include a focused regression test with each behavior change.

## Local checks

Install the package and matching local dependencies using the [checkout instructions](README.md). Install the extras used by the tests you are running.

```sh
python -m pip install pytest anyio
python -I -m pytest --import-mode=importlib tests
```

Use disposable instances for live integration tests. Record which backends and optional dependencies you exercised. Keep credentials and local environment files out of commits.
