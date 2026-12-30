"""Compute Hamming distance between two equal-length strings."""

from __future__ import annotations

import argparse


def hamming_distance(a: str, b: str) -> int:
    """Count positions at which equal-length strings `a` and `b` differ."""
    if len(a) != len(b):
        raise ValueError("Strings must have the exact same length.")
    return sum(1 for x, y in zip(a, b) if x != y)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute Hamming distance")
    parser.add_argument("first")
    parser.add_argument("second")
    args = parser.parse_args()

    try:
        print(hamming_distance(args.first, args.second))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
