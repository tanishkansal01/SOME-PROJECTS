"""Wrap paragraphs of text cleanly to a fixed column width."""

from __future__ import annotations

import argparse
import textwrap
from pathlib import Path


def wrap_text(text: str, width: int = 80) -> str:
    """Wrap each paragraph independently while preserving blank lines."""
    if width < 10:
        raise ValueError("Width must be at least 10 columns.")
    paragraphs = text.split("\n\n")
    wrapped = [
        textwrap.fill(p.strip(), width=width) if p.strip() else ""
        for p in paragraphs
    ]
    return "\n\n".join(wrapped)


def main() -> None:
    parser = argparse.ArgumentParser(description="Word-wrap text to a fixed width")
    parser.add_argument("file", type=Path, help="Input text file")
    parser.add_argument("-w", "--width", type=int, default=80, help="Target line width")
    args = parser.parse_args()

    try:
        print(wrap_text(args.file.read_text(encoding="utf-8"), args.width))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
