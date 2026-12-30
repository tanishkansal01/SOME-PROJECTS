"""Validate numeric IDs using the Luhn checksum algorithm."""

from __future__ import annotations

import argparse


def luhn_valid(number: str) -> bool:
    """Return True if the digit string passes the Luhn checksum check."""
    digits_str = number.replace(" ", "").replace("-", "")
    if len(digits_str) < 2 or not digits_str.isdigit():
        return False
    total = 0
    for idx, ch in enumerate(reversed(digits_str)):
        val = int(ch)
        if idx % 2 == 1:
            val *= 2
            if val > 9:
                val -= 9
        total += val
    return total % 10 == 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a number with the Luhn algorithm")
    parser.add_argument("number", help="Numeric identifier (spaces/hyphens ignored)")
    args = parser.parse_args()
    print("VALID" if luhn_valid(args.number) else "INVALID")


if __name__ == "__main__":
    main()
