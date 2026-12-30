"""Compute Levenshtein edit distance between two strings."""

from __future__ import annotations

import argparse


def edit_distance(src: str, dst: str) -> int:
    """Return minimum single-character edits (insert, delete, substitute)."""
    if len(src) < len(dst):
        src, dst = dst, src
    prev = list(range(len(dst) + 1))
    for i, ch_s in enumerate(src, start=1):
        curr = [i]
        for j, ch_d in enumerate(dst, start=1):
            cost = 0 if ch_s == ch_d else 1
            curr.append(min(curr[j - 1] + 1, prev[j] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1]


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute Levenshtein edit distance")
    parser.add_argument("first")
    parser.add_argument("second")
    args = parser.parse_args()
    print(edit_distance(args.first, args.second))


if __name__ == "__main__":
    main()
