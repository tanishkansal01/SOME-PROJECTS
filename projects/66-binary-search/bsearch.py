"""Binary search implementation returning target index and search steps."""

from __future__ import annotations

import argparse


def binary_search(items: list[int], target: int) -> tuple[int, list[int]]:
    """Search sorted `items` for `target`; return (index_or_-1, midpoint_trace)."""
    low, high = 0, len(items) - 1
    steps: list[int] = []
    while low <= high:
        mid = (low + high) // 2
        steps.append(mid)
        if items[mid] == target:
            return mid, steps
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, steps


def main() -> None:
    parser = argparse.ArgumentParser(description="Step-by-step binary search demo")
    parser.add_argument("target", type=int)
    parser.add_argument("numbers", nargs="+", type=int, help="Sorted list of integers")
    args = parser.parse_args()

    idx, steps = binary_search(args.numbers, args.target)
    print(f"Midpoint indices checked: {steps}")
    if idx >= 0:
        print(f"Found {args.target} at index {idx}.")
    else:
        print(f"{args.target} not found.")


if __name__ == "__main__":
    main()
