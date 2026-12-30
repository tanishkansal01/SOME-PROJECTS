"""Check whether a word or phrase is an isogram (no repeating letters)."""

from __future__ import annotations

import argparse


def is_isogram(text: str) -> bool:
    """Return True if no alphabetic letter repeats (case-insensitive)."""
    letters = [ch.lower() for ch in text if ch.isalpha()]
    return len(letters) == len(set(letters))


def main() -> None:
    parser = argparse.ArgumentParser(description="Check if a word is an isogram")
    parser.add_argument("text")
    args = parser.parse_args()
    print("YES — isogram." if is_isogram(args.text) else "NO — has repeating letters.")


if __name__ == "__main__":
    main()
