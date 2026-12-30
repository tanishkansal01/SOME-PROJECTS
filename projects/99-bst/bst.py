"""Binary Search Tree (BST) with insert, search, and traversals."""

from __future__ import annotations


class _BSTNode:
    def __init__(self, value: int) -> None:
        self.value = value
        self.left: _BSTNode | None = None
        self.right: _BSTNode | None = None


class BinarySearchTree:
    """Simple integer Binary Search Tree."""

    def __init__(self) -> None:
        self.root: _BSTNode | None = None

    def insert(self, value: int) -> None:
        if self.root is None:
            self.root = _BSTNode(value)
            return
        curr = self.root
        while True:
            if value < curr.value:
                if curr.left is None:
                    curr.left = _BSTNode(value)
                    return
                curr = curr.left
            elif value > curr.value:
                if curr.right is None:
                    curr.right = _BSTNode(value)
                    return
                curr = curr.right
            else:
                return

    def contains(self, value: int) -> bool:
        curr = self.root
        while curr is not None:
            if value == curr.value:
                return True
            curr = curr.left if value < curr.value else curr.right
        return False

    def inorder(self) -> list[int]:
        out: list[int] = []

        def _walk(node: _BSTNode | None) -> None:
            if node is None:
                return
            _walk(node.left)
            out.append(node.value)
            _walk(node.right)

        _walk(self.root)
        return out


if __name__ == "__main__":
    tree = BinarySearchTree()
    for num in (5, 3, 7, 1, 4, 6, 8):
        tree.insert(num)
    print("Inorder:", tree.inorder())
