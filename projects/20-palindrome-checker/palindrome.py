"""Palindrome checker CLI ignoring case, spaces, and punctuation."""

from __future__ import annotations

import argparse
import re

NON_ALNUM_RE = re.compile(r"[^a-z0-9]")


def normalize(text: str) -> str:
    """Keep only lowercase ASCII letters and digits."""
    return NON_ALNUM_RE.sub("", text.lower())


def is_palindrome(text: str) -> bool:
    """Return True if `text` reads the same forward and backward."""
    cleaned = normalize(text)
    return cleaned == cleaned[::-1]


def main() -> None:
    parser = argparse.ArgumentParser(description="Check if text is a palindrome")
    parser.add_argument("text", help="Word or phrase to check")
    args = parser.parse_args()

    if is_palindrome(args.text):
        print(f'"{args.text}" IS a palindrome.')
    else:
        print(f'"{args.text}" is NOT a palindrome.')


if __name__ == "__main__":
    main()
