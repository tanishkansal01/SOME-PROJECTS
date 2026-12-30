"""Fixed-capacity circular ring buffer."""

from __future__ import annotations

from typing import Generic, TypeVar

T = TypeVar("T")


class RingBuffer(Generic[T]):
    """FIFO ring buffer that overwrites the oldest item when full."""

    def __init__(self, capacity: int) -> None:
        if capacity < 1:
            raise ValueError("Capacity must be at least 1.")
        self.capacity = capacity
        self._buf: list[T | None] = [None] * capacity
        self._head = 0
        self._size = 0

    def push(self, item: T) -> None:
        idx = (self._head + self._size) % self.capacity
        self._buf[idx] = item
        if self._size < self.capacity:
            self._size += 1
        else:
            self._head = (self._head + 1) % self.capacity

    def pop(self) -> T:
        if self._size == 0:
            raise IndexError("Pop from empty RingBuffer.")
        item = self._buf[self._head]
        self._buf[self._head] = None
        self._head = (self._head + 1) % self.capacity
        self._size -= 1
        return item  # type: ignore[return-value]

    def to_list(self) -> list[T]:
        return [self._buf[(self._head + i) % self.capacity] for i in range(self._size)]  # type: ignore[misc]


if __name__ == "__main__":
    rb: RingBuffer[int] = RingBuffer(3)
    for x in (1, 2, 3, 4):
        rb.push(x)
    print("Buffer contents:", rb.to_list())
