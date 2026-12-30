"""Simple terminal flashcard study session."""

from __future__ import annotations

import json
import random
from pathlib import Path

DEFAULT_DECK: list[dict[str, str]] = [
    {"front": "HTTP 200", "back": "OK — request succeeded"},
    {"front": "HTTP 401", "back": "Unauthorized — authentication required"},
    {"front": "HTTP 403", "back": "Forbidden — authenticated but not permitted"},
    {"front": "HTTP 404", "back": "Not Found — resource does not exist"},
    {"front": "O(1)", "back": "Constant time complexity"},
]


def load_deck(path: Path | None = None) -> list[dict[str, str]]:
    """Load flashcards from a JSON file or return the built-in sample deck."""
    if path is None or not path.exists():
        return list(DEFAULT_DECK)
    return json.loads(path.read_text(encoding="utf-8"))


def check_answer(expected: str, given: str) -> bool:
    """Compare answers case-insensitively ignoring surrounding whitespace."""
    return expected.strip().lower() == given.strip().lower()


def study(deck: list[dict[str, str]], shuffle: bool = True) -> tuple[int, int]:
    """Run an interactive flashcard session and return (known, total)."""
    cards = list(deck)
    if shuffle:
        random.shuffle(cards)
    known = 0
    for idx, card in enumerate(cards, start=1):
        print(f"\nCard {idx}/{len(cards)}: {card['front']}")
        input("Press Enter to reveal answer...")
        print(f"Answer: {card['back']}")
        mark = input("Did you know it? (y/n): ").strip().lower()
        if mark == "y":
            known += 1
    print(f"\nSession complete: {known}/{len(cards)} known.")
    return known, len(cards)


if __name__ == "__main__":
    study(load_deck())
