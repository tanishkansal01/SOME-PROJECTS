"""Disjoint Set Union (Union-Find) with path compression and union by rank."""

from __future__ import annotations


class DisjointSet:
    """Track disjoint subsets with near-constant-time union and find."""

    def __init__(self, items: list[int] | None = None) -> None:
        self._parent: dict[int, int] = {}
        self._rank: dict[int, int] = {}
        for item in items or []:
            self.make_set(item)

    def make_set(self, x: int) -> None:
        if x not in self._parent:
            self._parent[x] = x
            self._rank[x] = 0

    def find(self, x: int) -> int:
        self.make_set(x)
        if self._parent[x] != x:
            self._parent[x] = self.find(self._parent[x])
        return self._parent[x]

    def union(self, a: int, b: int) -> bool:
        """Merge sets containing `a` and `b`; return True if merged."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self._rank[ra] < self._rank[rb]:
            ra, rb = rb, ra
        self._parent[rb] = ra
        if self._rank[ra] == self._rank[rb]:
            self._rank[ra] += 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)


if __name__ == "__main__":
    dsu = DisjointSet([1, 2, 3, 4])
    dsu.union(1, 2)
    dsu.union(2, 3)
    print("1 connected to 3:", dsu.connected(1, 3))
    print("1 connected to 4:", dsu.connected(1, 4))
