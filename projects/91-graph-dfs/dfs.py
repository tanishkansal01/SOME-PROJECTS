"""Depth-First Search traversal and directed graph cycle detection."""

from __future__ import annotations


def dfs_order(graph: dict[str, list[str]], start: str) -> list[str]:
    """Return DFS visit order starting from `start`."""
    if start not in graph:
        return []
    visited: set[str] = set()
    order: list[str] = []

    def _visit(node: str) -> None:
        visited.add(node)
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                _visit(neighbor)

    _visit(start)
    return order


def has_cycle_directed(graph: dict[str, list[str]]) -> bool:
    """Return True if a directed graph contains at least one cycle."""
    # 0 = unvisited, 1 = visiting, 2 = done
    state: dict[str, int] = {}

    def _dfs(node: str) -> bool:
        state[node] = 1
        for neighbor in graph.get(node, []):
            n_state = state.get(neighbor, 0)
            if n_state == 1:
                return True
            if n_state == 0 and _dfs(neighbor):
                return True
        state[node] = 2
        return False

    return any(state.get(node, 0) == 0 and _dfs(node) for node in graph)


if __name__ == "__main__":
    sample = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    print("DFS from A:", dfs_order(sample, "A"))
    print("Has cycle :", has_cycle_directed(sample))
