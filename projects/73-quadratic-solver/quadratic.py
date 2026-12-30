"""Solve quadratic equations ax^2 + bx + c = 0 (real or complex roots)."""

from __future__ import annotations

import argparse
import cmath
import math


def solve_quadratic(a: float, b: float, c: float) -> tuple[complex | float, complex | float]:
    """Return the two roots of ax^2 + bx + c = 0."""
    if a == 0:
        raise ValueError("Coefficient 'a' must be non-zero.")
    disc = b * b - 4 * a * c
    if disc >= 0:
        sqrt_d = math.sqrt(disc)
        return (-b + sqrt_d) / (2 * a), (-b - sqrt_d) / (2 * a)
    sqrt_d = cmath.sqrt(disc)
    return (-b + sqrt_d) / (2 * a), (-b - sqrt_d) / (2 * a)


def main() -> None:
    parser = argparse.ArgumentParser(description="Solve ax^2 + bx + c = 0")
    parser.add_argument("a", type=float)
    parser.add_argument("b", type=float)
    parser.add_argument("c", type=float)
    args = parser.parse_args()

    try:
        r1, r2 = solve_quadratic(args.a, args.b, args.c)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc
    print(f"Root 1: {r1}")
    print(f"Root 2: {r2}")


if __name__ == "__main__":
    main()
