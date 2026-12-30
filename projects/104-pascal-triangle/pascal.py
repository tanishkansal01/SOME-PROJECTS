"""Generate rows of Pascal's triangle."""

from __future__ import annotations

import argparse


def pascal_triangle(rows: int) -> list[list[int]]:
    """Return the first `rows` rows of Pascal's triangle."""
    if rows < 0:
        raise ValueError("Row count must be non-negative.")
    triangle: list[list[int]] = []
    for r in range(rows):
        row = [1] * (r + 1)
        for c in range(1, r):
            row[c] = triangle[r - 1][c - 1] + triangle[r - 1][c]
        triangle.append(row)
    return triangle


def main() -> None:
    parser = argparse.ArgumentParser(description="Print Pascal's triangle")
    parser.add_argument("rows", type=int)
    args = parser.parse_args()

    try:
        for row in pascal_triangle(args.rows):
            print(" ".join(str(x) for x in row))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
