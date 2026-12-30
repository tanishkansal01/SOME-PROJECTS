"""Check whether an integer is an Armstrong (narcissistic) number."""

from __future__ import annotations

import argparse


def is_armstrong(n: int) -> bool:
    """Return True if `n` equals the sum of its digits raised to the digit count."""
    if n < 0:
        return False
    digits = [int(ch) for ch in str(n)]
    power = len(digits)
    return sum(d ** power for d in digits) == n


def main() -> None:
    parser = argparse.ArgumentParser(description="Check Armstrong numbers")
    parser.add_argument("number", type=int)
    args = parser.parse_args()
    print(f"{args.number} {'IS' if is_armstrong(args.number) else 'is NOT'} an Armstrong number.")


if __name__ == "__main__":
    main()
