"""Convert between integers (1-3999) and Roman numerals."""

from __future__ import annotations

import argparse

ROMAN_TABLE: tuple[tuple[int, str], ...] = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)

ROMAN_VALUES: dict[str, int] = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def int_to_roman(value: int) -> str:
    """Convert an integer in [1, 3999] to a Roman numeral string."""
    if not 1 <= value <= 3999:
        raise ValueError("Integer must be between 1 and 3999.")
    out: list[str] = []
    remaining = value
    for arabic, symbol in ROMAN_TABLE:
        count, remaining = divmod(remaining, arabic)
        out.append(symbol * count)
    return "".join(out)


def roman_to_int(roman: str) -> int:
    """Convert a Roman numeral string to an integer."""
    text = roman.strip().upper()
    if not text or any(ch not in ROMAN_VALUES for ch in text):
        raise ValueError(f"Invalid Roman numeral '{roman}'.")
    total = 0
    prev = 0
    for ch in reversed(text):
        val = ROMAN_VALUES[ch]
        total += -val if val < prev else val
        prev = val
    if int_to_roman(total) != text:
        raise ValueError(f"Invalid Roman numeral '{roman}'.")
    return total


def main() -> None:
    parser = argparse.ArgumentParser(description="Integer <-> Roman numeral converter")
    parser.add_argument("value", help="Integer (1-3999) or Roman numeral (e.g. XIV)")
    args = parser.parse_args()

    try:
        if args.value.isdigit():
            print(int_to_roman(int(args.value)))
        else:
            print(roman_to_int(args.value))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
