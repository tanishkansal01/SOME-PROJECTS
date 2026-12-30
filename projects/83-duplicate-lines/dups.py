"""Find duplicate lines in a text file."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path


def find_duplicates(text: str, ignore_blank: bool = True) -> dict[str, int]:
    """Return mapping of duplicated lines to their occurrence count."""
    lines = [line.rstrip("\r\n") for line in text.splitlines()]
    if ignore_blank:
        lines = [line for line in lines if line.strip()]
    counts = Counter(lines)
    return {line: count for line, count in counts.items() if count > 1}


def main() -> None:
    parser = argparse.ArgumentParser(description="Find duplicate lines in a file")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()

    dups = find_duplicates(args.file.read_text(encoding="utf-8"))
    if not dups:
        print("No duplicate lines found.")
        return
    for line, count in dups.items():
        print(f"{count}x  {line}")


if __name__ == "__main__":
    main()
