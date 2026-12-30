"""Dijkstra's shortest path algorithm for non-negative weighted graphs."""

from __future__ import annotations

import heapq


def dijkstra(graph: dict[str, list[tuple[str, float]]], start: str) -> dict[str, float]:
    """Return shortest distance from `start` to every reachable node."""
    distances: dict[str, float] = {start: 0.0}
    heap: list[tuple[float, str]] = [(0.0, start)]

    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances.get(node, float("inf")):
            continue
        for neighbor, weight in graph.get(node, []):
            if weight < 0:
                raise ValueError("Dijkstra's algorithm requires non-negative edge weights.")
            cand = dist + weight
            if cand < distances.get(neighbor, float("inf")):
                distances[neighbor] = cand
                heapq.heappush(heap, (cand, neighbor))
    return distances


if __name__ == "__main__":
    sample = {
        "A": [("B", 2), ("C", 5)],
        "B": [("C", 1), ("D", 4)],
        "C": [("D", 1)],
        "D": [],
    }
    print("Distances from A:", dijkstra(sample, "A"))
