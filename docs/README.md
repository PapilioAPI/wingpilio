# Papilio Wings documentation

[Query guide](wings.md) covers Python objects, prepared keys, integer
buffers and the memory cost of joins. The [operator table](wings-linq.md)
maps LINQ operations to the corresponding Python calls.

## Execution

Queries compose lazily. Preparation evaluates registered selectors once
per row. Rebuild a prepared collection after its keys change. Native code
handles compatible layouts and the Python implementation handles other keys.
