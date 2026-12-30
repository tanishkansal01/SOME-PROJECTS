"""Topological sort for DAGs using Kahn's algorithm."""

from __future__ import annotations

from collections import deque


def topological_sort(graph: dict[str, list[str]]) -> list[str]:
    """Return a topological ordering of nodes; raise ValueError if a cycle exists."""
    indegree: dict[str, int] = {node: 0 for node in graph}
    for neighbors in graph.values():
        for nxt in neighbors:
            indegree[nxt] = indegree.get(nxt, 0) + 1

    queue: deque[str] = deque(sorted(node for node, deg in indegree.items() if deg == 0))
    order: list[str] = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    if len(order) != len(indegree):
        raise ValueError("Graph contains a cycle; topological sort is impossible.")
    return order


if __name__ == "__main__":
    dag = {"build": ["test"], "lint": ["test"], "test": ["deploy"], "deploy": []}
    print("Order:", topological_sort(dag))
