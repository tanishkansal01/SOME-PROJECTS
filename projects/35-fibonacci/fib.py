"""Fibonacci sequence generator and nth-term calculator CLI."""

from __future__ import annotations

import argparse


def fibonacci_sequence(count: int) -> list[int]:
    """Return the first `count` Fibonacci numbers starting from 0."""
    if count < 0:
        raise ValueError("Count must be non-negative.")
    seq: list[int] = []
    a, b = 0, 1
    for _ in range(count):
        seq.append(a)
        a, b = b, a + b
    return seq


def fibonacci_nth(n: int) -> int:
    """Return the 0-indexed nth Fibonacci number."""
    if n < 0:
        raise ValueError("Index must be non-negative.")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def main() -> None:
    parser = argparse.ArgumentParser(description="Fibonacci Sequence CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    seq_p = sub.add_parser("list", help="Print the first N Fibonacci numbers")
    seq_p.add_argument("count", type=int)

    nth_p = sub.add_parser("nth", help="Print the 0-indexed Nth Fibonacci number")
    nth_p.add_argument("index", type=int)
    args = parser.parse_args()

    try:
        if args.command == "list":
            print(" ".join(str(x) for x in fibonacci_sequence(args.count)))
        else:
            print(fibonacci_nth(args.index))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
