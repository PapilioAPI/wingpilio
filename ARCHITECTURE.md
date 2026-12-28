# Wings architecture

Compose lazy in-memory queries, prepare keys and run native grouping, joins and lookups.

## Usage boundary

Compose lazy operations and consume them when the result is needed. A source build of the native code requires a C toolchain.

## Package boundary

The repository builds `wings` from the directory of the same name at the repository root. Start at [the public API](wings/__init__.py).

## Family dependencies

```mermaid
graph LR
    wings --> papilio-helpers

```

The Python package calls the extension built from `bindings/`. The C implementation lives in `native/`. CMake installs the extension into the wheel.
