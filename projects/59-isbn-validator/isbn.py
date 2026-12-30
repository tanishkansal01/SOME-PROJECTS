"""Validate ISBN-10 and ISBN-13 checksums."""

from __future__ import annotations

import argparse


def _clean_isbn(raw: str) -> str:
    return raw.replace("-", "").replace(" ", "").upper()


def is_valid_isbn10(raw: str) -> bool:
    """Validate a 10-character ISBN checksum."""
    code = _clean_isbn(raw)
    if len(code) != 10 or not code[:9].isdigit() or (not code[9].isdigit() and code[9] != "X"):
        return False
    total = sum((10 - i) * int(code[i]) for i in range(9))
    total += 10 if code[9] == "X" else int(code[9])
    return total % 11 == 0


def is_valid_isbn13(raw: str) -> bool:
    """Validate a 13-digit ISBN checksum."""
    code = _clean_isbn(raw)
    if len(code) != 13 or not code.isdigit():
        return False
    total = sum(int(ch) * (1 if i % 2 == 0 else 3) for i, ch in enumerate(code))
    return total % 10 == 0


def is_valid_isbn(raw: str) -> bool:
    """Validate either ISBN-10 or ISBN-13."""
    return is_valid_isbn10(raw) or is_valid_isbn13(raw)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate ISBN-10 or ISBN-13 numbers")
    parser.add_argument("isbn", help="ISBN string (hyphens allowed)")
    args = parser.parse_args()
    print("VALID" if is_valid_isbn(args.isbn) else "INVALID")


if __name__ == "__main__":
    main()
