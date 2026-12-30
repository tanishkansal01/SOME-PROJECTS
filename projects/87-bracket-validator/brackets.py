"""Validate balanced parentheses, brackets, and braces using a stack."""

from __future__ import annotations

import argparse

PAIRS: dict[str, str] = {")": "(", "]": "[", "}": "{"}
OPENERS = set(PAIRS.values())


def is_balanced(text: str) -> bool:
    """Return True if all (), [], and {} brackets are properly matched and nested."""
    stack: list[str] = []
    for ch in text:
        if ch in OPENERS:
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack[-1] != PAIRS[ch]:
                return False
            stack.pop()
    return len(stack) == 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Check if brackets in text are balanced")
    parser.add_argument("text")
    args = parser.parse_args()
    print("BALANCED" if is_balanced(args.text) else "UNBALANCED")


if __name__ == "__main__":
    main()
