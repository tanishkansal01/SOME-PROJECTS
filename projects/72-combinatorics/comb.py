"""Factorial, permutation (nPr), and combination (nCr) CLI calculator."""

from __future__ import annotations

import argparse
import math


def factorial(n: int) -> int:
    """Return n! for non-negative integer n."""
    if n < 0:
        raise ValueError("n must be non-negative.")
    return math.factorial(n)


def permutations(n: int, r: int) -> int:
    """Return nPr."""
    if n < 0 or r < 0 or r > n:
        raise ValueError("Require 0 <= r <= n.")
    return math.perm(n, r)


def combinations(n: int, r: int) -> int:
    """Return nCr."""
    if n < 0 or r < 0 or r > n:
        raise ValueError("Require 0 <= r <= n.")
    return math.comb(n, r)


def main() -> None:
    parser = argparse.ArgumentParser(description="Combinatorics calculator")
    sub = parser.add_subparsers(dest="command", required=True)

    f_p = sub.add_parser("fact", help="Compute n!")
    f_p.add_argument("n", type=int)

    p_p = sub.add_parser("perm", help="Compute nPr")
    p_p.add_argument("n", type=int)
    p_p.add_argument("r", type=int)

    c_p = sub.add_parser("comb", help="Compute nCr")
    c_p.add_argument("n", type=int)
    c_p.add_argument("r", type=int)
    args = parser.parse_args()

    try:
        if args.command == "fact":
            print(factorial(args.n))
        elif args.command == "perm":
            print(permutations(args.n, args.r))
        else:
            print(combinations(args.n, args.r))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
