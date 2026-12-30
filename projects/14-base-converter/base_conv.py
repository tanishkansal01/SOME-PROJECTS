"""Number base converter for binary, octal, decimal, and hexadecimal."""

from __future__ import annotations

import argparse

BASE_NAMES: dict[str, int] = {
    "bin": 2,
    "oct": 8,
    "dec": 10,
    "hex": 16,
}


def convert_base(value: str, src_base: int, dst_base: int) -> str:
    """Convert an integer string from src_base to dst_base (supports 2, 8, 10, 16)."""
    if src_base not in BASE_NAMES.values() or dst_base not in BASE_NAMES.values():
        raise ValueError("Supported bases are 2, 8, 10, and 16.")
    number = int(value.strip(), src_base)
    sign = "-" if number < 0 else ""
    abs_num = abs(number)

    if dst_base == 2:
        return f"{sign}{abs_num:b}"
    if dst_base == 8:
        return f"{sign}{abs_num:o}"
    if dst_base == 10:
        return f"{sign}{abs_num:d}"
    return f"{sign}{abs_num:X}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert integers between bin/oct/dec/hex")
    parser.add_argument("value", help="Input integer value")
    parser.add_argument("src", choices=["bin", "oct", "dec", "hex"], help="Source base")
    parser.add_argument("dst", choices=["bin", "oct", "dec", "hex"], help="Target base")
    args = parser.parse_args()

    try:
        result = convert_base(args.value, BASE_NAMES[args.src], BASE_NAMES[args.dst])
        print(result)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
