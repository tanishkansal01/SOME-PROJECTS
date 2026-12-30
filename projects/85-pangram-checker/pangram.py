"""Check whether a sentence is a pangram (contains all 26 English letters)."""

from __future__ import annotations

import argparse
import string

ALPHABET = set(string.ascii_lowercase)


def missing_letters(text: str) -> list[str]:
    """Return sorted list of alphabet letters absent from `text`."""
    present = {ch.lower() for ch in text if ch.isascii() and ch.isalpha()}
    return sorted(ALPHABET - present)


def is_pangram(text: str) -> bool:
    """Return True if `text` contains every letter a-z at least once."""
    return len(missing_letters(text)) == 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Check if text is a pangram")
    parser.add_argument("text")
    args = parser.parse_args()

    missing = missing_letters(args.text)
    if not missing:
        print("YES — it is a pangram.")
    else:
        print(f"NO — missing: {''.join(missing)}")


if __name__ == "__main__":
    main()
