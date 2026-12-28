# Contributing to Papilio Wings

Use regular CPython 3.11 through 3.14 with development headers, a C11 compiler,
CMake 3.26 or newer and pip 25.1 or newer in a virtual environment.
Read the [guide](docs/README.md) before changing public behavior.

```sh
python -m pip install --group dev ../papilio-tools .
python -m ruff check .
python -m ruff format --check .
python -m pyright --pythonpath "$(command -v python)"
python -m pytest
```

Run the kernel tests independently of the Python bindings.

```sh
cmake -S native -B build/native
cmake --build build/native
ctest --test-dir build/native --output-on-failure
```

Keep Python argument handling and buffer lifetimes in `bindings/`. Document
ownership when adding a buffer path. Test empty inputs, errors and boundaries
alongside the normal case. Reinstall after changing compiled sources.
