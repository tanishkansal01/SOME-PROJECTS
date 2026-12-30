"""Find the shortest path in an unweighted graph using Breadth-First Search."""

from __future__ import annotations

from collections import deque


def shortest_path(graph: dict[str, list[str]], start: str, goal: str) -> list[str] | None:
    """Return shortest node path from `start` to `goal`, or None if unreachable."""
    if start == goal:
        return [start] if start in graph else None
    queue: deque[list[str]] = deque([[start]])
    visited: set[str] = {start}

    while queue:
        path = queue.popleft()
        node = path[-1]
        for neighbor in graph.get(node, []):
            if neighbor == goal:
                return path + [neighbor]
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])
    return None


if __name__ == "__main__":
    sample_graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("Shortest A -> F:", shortest_path(sample_graph, "A", "F"))
