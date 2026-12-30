"""Generate and inspect Collatz sequences."""

from __future__ import annotations

import argparse


def collatz_sequence(n: int) -> list[int]:
    """Return the Collatz sequence starting at positive integer `n` until 1."""
    if n < 1:
        raise ValueError("Starting value must be a positive integer.")
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    return seq


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Collatz sequence")
    parser.add_argument("start", type=int)
    args = parser.parse_args()

    try:
        seq = collatz_sequence(args.start)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc
    print(f"Steps: {len(seq) - 1} | Peak: {max(seq)}")
    print(" -> ".join(str(x) for x in seq))


if __name__ == "__main__":
    main()
