"""Find proper divisors and test whether an integer is a perfect number."""

from __future__ import annotations

import argparse
import math


def proper_divisors(n: int) -> list[int]:
    """Return sorted proper divisors of integer `n` (> 1)."""
    if n <= 1:
        return []
    divs = {1}
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            divs.add(d)
            divs.add(n // d)
    return sorted(divs)


def is_perfect(n: int) -> bool:
    """Return True if `n` equals the sum of its proper divisors."""
    return n > 1 and sum(proper_divisors(n)) == n


def main() -> None:
    parser = argparse.ArgumentParser(description="Check if an integer is a perfect number")
    parser.add_argument("number", type=int)
    args = parser.parse_args()

    divs = proper_divisors(args.number)
    print(f"Proper divisors: {divs}")
    print(f"{args.number} {'IS' if is_perfect(args.number) else 'is NOT'} a perfect number.")


if __name__ == "__main__":
    main()
