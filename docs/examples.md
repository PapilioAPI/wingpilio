# Wings examples

## Quick start

```python
import wings as wings

values = wings.query([3, 1, 2, 2])
assert values.where(lambda n: n > 1).order_by().to_list() == [2, 2, 3]
```

## Guides

| Module | Use |
| --- | --- |
| [Query](wings.md) | Filter and project ordinary Python objects. |
| [Prepare](wings.md) | Reuse selected keys across repeated queries. |
| [Join](wings.md) | Match records and read matching pairs on demand. |
| [LINQ](wings-linq.md) | Find the matching Python operator for a LINQ query. |
