"""Vector dot product, magnitude, and cosine similarity utilities."""

from __future__ import annotations

import math


def dot_product(a: list[float], b: list[float]) -> float:
    if len(a) != len(b) or not a:
        raise ValueError("Vectors must be non-empty and equal length.")
    return sum(x * y for x, y in zip(a, b))


def magnitude(v: list[float]) -> float:
    if not v:
        raise ValueError("Vector cannot be empty.")
    return math.sqrt(sum(x * x for x in v))


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Return cosine similarity between two non-zero vectors."""
    mag_a, mag_b = magnitude(a), magnitude(b)
    if mag_a == 0 or mag_b == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors.")
    return round(dot_product(a, b) / (mag_a * mag_b), 6)


if __name__ == "__main__":
    u, v = [1.0, 2.0, 3.0], [2.0, 4.0, 6.0]
    print("Dot product:", dot_product(u, v))
    print("Cosine sim :", cosine_similarity(u, v))
