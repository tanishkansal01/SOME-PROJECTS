"""Count total, blank, comment, and code lines in a source file."""

from __future__ import annotations

import argparse
from pathlib import Path


def count_lines(text: str, comment_prefix: str = "#") -> dict[str, int]:
    """Classify lines into total, blank, comment, and code counts."""
    blank = comment = code = 0
    lines = text.splitlines()
    for raw in lines:
        stripped = raw.strip()
        if not stripped:
            blank += 1
        elif comment_prefix and stripped.startswith(comment_prefix):
            comment += 1
        else:
            code += 1
    return {"total": len(lines), "code": code, "comment": comment, "blank": blank}


def main() -> None:
    parser = argparse.ArgumentParser(description="Count lines of code in a file")
    parser.add_argument("file", type=Path)
    parser.add_argument("--comment", default="#", help="Comment line prefix (default: '#')")
    args = parser.parse_args()

    stats = count_lines(args.file.read_text(encoding="utf-8"), args.comment)
    for key, val in stats.items():
        print(f"{key:<8}: {val}")


if __name__ == "__main__":
    main()
