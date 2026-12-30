"""Text statistics and word frequency analyzer."""

from __future__ import annotations

import argparse
import math
import re
from collections import Counter
from pathlib import Path

WORD_RE = re.compile(r"[A-Za-z0-9']+")
SENTENCE_RE = re.compile(r"[.!?]+")


def analyze_text(text: str, top_n: int = 5) -> dict[str, object]:
    """Compute basic readability and frequency stats for a block of text."""
    words = [w.lower() for w in WORD_RE.findall(text)]
    sentences = [s.strip() for s in SENTENCE_RE.split(text) if s.strip()]
    word_count = len(words)
    reading_time_min = math.ceil(word_count / 200) if word_count else 0

    return {
        "characters": len(text),
        "words": word_count,
        "unique_words": len(set(words)),
        "sentences": len(sentences),
        "reading_time_min": reading_time_min,
        "top_words": Counter(words).most_common(top_n),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze text files or inline text")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("-f", "--file", type=Path, help="Path to text file")
    source.add_argument("-t", "--text", help="Inline text to analyze")
    parser.add_argument("--top", type=int, default=5, help="Number of top words to display")
    args = parser.parse_args()

    content = args.file.read_text(encoding="utf-8") if args.file else args.text
    stats = analyze_text(content, top_n=max(1, args.top))

    print(f"Characters   : {stats['characters']}")
    print(f"Words        : {stats['words']}")
    print(f"Unique words : {stats['unique_words']}")
    print(f"Sentences    : {stats['sentences']}")
    print(f"Reading time : ~{stats['reading_time_min']} min")
    print("Top words    :")
    for word, count in stats["top_words"]:
        print(f"  {word:<15} {count}")


if __name__ == "__main__":
    main()
