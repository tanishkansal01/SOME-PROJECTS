"""Rank most common words in text while filtering common stopwords."""

from __future__ import annotations

import argparse
import re
from collections import Counter

WORD_RE = re.compile(r"[A-Za-z]+")
STOPWORDS: frozenset[str] = frozenset({
    "the", "and", "for", "that", "this", "with", "from", "are", "was", "were",
    "have", "has", "had", "not", "but", "you", "your", "all", "can", "will",
    "is", "in", "on", "at", "to", "of", "a", "an", "it", "be", "as", "by", "or",
})


def rank_words(text: str, top_n: int = 10) -> list[tuple[str, int]]:
    """Return top `top_n` non-stopword tokens sorted by frequency."""
    words = [w.lower() for w in WORD_RE.findall(text) if w.lower() not in STOPWORDS]
    return Counter(words).most_common(top_n)


def main() -> None:
    parser = argparse.ArgumentParser(description="Rank non-stopword frequencies")
    parser.add_argument("text")
    parser.add_argument("-n", "--top", type=int, default=10)
    args = parser.parse_args()
    for word, count in rank_words(args.text, max(1, args.top)):
        print(f"{word:<15} {count}")


if __name__ == "__main__":
    main()
