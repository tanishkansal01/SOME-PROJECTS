"""Singly linked list with append, delete, and in-place reversal."""

from __future__ import annotations


class _Node:
    def __init__(self, value: int, nxt: _Node | None = None) -> None:
        self.value = value
        self.next = nxt


class LinkedList:
    """Minimal singly linked list."""

    def __init__(self) -> None:
        self.head: _Node | None = None

    def append(self, value: int) -> None:
        node = _Node(value)
        if self.head is None:
            self.head = node
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = node

    def reverse(self) -> None:
        prev: _Node | None = None
        curr = self.head
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.head = prev

    def to_list(self) -> list[int]:
        items: list[int] = []
        curr = self.head
        while curr is not None:
            items.append(curr.value)
            curr = curr.next
        return items


if __name__ == "__main__":
    ll = LinkedList()
    for v in (10, 20, 30):
        ll.append(v)
    ll.reverse()
    print("Reversed:", ll.to_list())
