"""Anagram checker and word grouping CLI."""

from __future__ import annotations

import argparse
from collections import defaultdict


def canonical_key(text: str) -> str:
    """Return sorted lowercase alphanumeric characters as an anagram signature."""
    return "".join(sorted(ch.lower() for ch in text if ch.isalnum()))


def are_anagrams(first: str, second: str) -> bool:
    """Return True if two strings are anagrams of each other."""
    return canonical_key(first) == canonical_key(second)


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Group words that are anagrams of each other."""
    groups: dict[str, list[str]] = defaultdict(list)
    for word in words:
        groups[canonical_key(word)].append(word)
    return list(groups.values())


def main() -> None:
    parser = argparse.ArgumentParser(description="Check or group anagrams")
    parser.add_argument("words", nargs="+", help="Two or more words to compare/group")
    args = parser.parse_args()

    if len(args.words) == 2:
        result = "are" if are_anagrams(args.words[0], args.words[1]) else "are NOT"
        print(f'"{args.words[0]}" and "{args.words[1]}" {result} anagrams.')
    else:
        for group in group_anagrams(args.words):
            print(", ".join(group))


if __name__ == "__main__":
    main()
