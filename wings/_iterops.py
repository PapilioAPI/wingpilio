from collections import deque
from collections.abc import Generator, Iterable
from typing import TypeVar

T = TypeVar("T")


def skip_tail(source: Iterable[T], count: int, /) -> Generator[T, None, None]:
    if not count:
        yield from source
        return
    tail: deque[T] = deque()
    for item in source:
        if len(tail) == count:
            yield tail.popleft()
        tail.append(item)


def take_tail(source: Iterable[T], count: int, /) -> Generator[T, None, None]:
    if count:
        # A dynamically grown deque also supports limits larger than Py_ssize_t.
        tail: deque[T] = deque()
        for item in source:
            if len(tail) == count:
                tail.popleft()
            tail.append(item)
        yield from tail
