"""Analyze ASCII letter frequency distribution in text."""

from __future__ import annotations

import argparse
from collections import Counter


def letter_frequencies(text: str) -> dict[str, float]:
    """Return percentage frequency for each ASCII letter present in `text`."""
    letters = [ch.lower() for ch in text if ch.isascii() and ch.isalpha()]
    if not letters:
        return {}
    total = len(letters)
    counts = Counter(letters)
    return {char: round(count * 100.0 / total, 2) for char, count in counts.most_common()}


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute letter frequencies")
    parser.add_argument("text", help="Text to analyze")
    args = parser.parse_args()

    freqs = letter_frequencies(args.text)
    if not freqs:
        print("No ASCII letters found.")
        return
    for letter, pct in freqs.items():
        bar = "#" * max(1, int(pct / 2))
        print(f"{letter}  {pct:>5.2f}%  {bar}")


if __name__ == "__main__":
    main()
