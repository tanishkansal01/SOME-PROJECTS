"""Binary min-heap priority queue implemented from scratch."""

from __future__ import annotations


class MinHeap:
    """Minimal array-backed binary min-heap for comparable items."""

    def __init__(self) -> None:
        self._items: list[int] = []

    def __len__(self) -> int:
        return len(self._items)

    def push(self, value: int) -> None:
        self._items.append(value)
        self._sift_up(len(self._items) - 1)

    def pop(self) -> int:
        if not self._items:
            raise IndexError("Pop from empty MinHeap.")
        top = self._items[0]
        last = self._items.pop()
        if self._items:
            self._items[0] = last
            self._sift_down(0)
        return top

    def peek(self) -> int:
        if not self._items:
            raise IndexError("Peek from empty MinHeap.")
        return self._items[0]

    def _sift_up(self, idx: int) -> None:
        while idx > 0:
            parent = (idx - 1) // 2
            if self._items[idx] < self._items[parent]:
                self._items[idx], self._items[parent] = self._items[parent], self._items[idx]
                idx = parent
            else:
                break

    def _sift_down(self, idx: int) -> None:
        n = len(self._items)
        while True:
            smallest = idx
            left, right = 2 * idx + 1, 2 * idx + 2
            if left < n and self._items[left] < self._items[smallest]:
                smallest = left
            if right < n and self._items[right] < self._items[smallest]:
                smallest = right
            if smallest == idx:
                break
            self._items[idx], self._items[smallest] = self._items[smallest], self._items[idx]
            idx = smallest


if __name__ == "__main__":
    heap = MinHeap()
    for val in (7, 2, 9, 1, 5):
        heap.push(val)
    print("Sorted via heap:", [heap.pop() for _ in range(len(heap))])
