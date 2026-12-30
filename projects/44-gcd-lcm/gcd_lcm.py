"""Compute GCD and LCM for two or more integers."""

from __future__ import annotations

import argparse
import math
from functools import reduce


def compute_gcd(values: list[int]) -> int:
    """Return the greatest common divisor of a non-empty list of integers."""
    if not values:
        raise ValueError("Provide at least one integer.")
    return reduce(math.gcd, values)


def compute_lcm(values: list[int]) -> int:
    """Return the least common multiple of a non-empty list of integers."""
    if not values:
        raise ValueError("Provide at least one integer.")
    return reduce(math.lcm, values)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute GCD and LCM")
    parser.add_argument("numbers", nargs="+", type=int, help="Two or more integers")
    args = parser.parse_args()

    print(f"GCD: {compute_gcd(args.numbers)}")
    print(f"LCM: {compute_lcm(args.numbers)}")


if __name__ == "__main__":
    main()
