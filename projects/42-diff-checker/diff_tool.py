"""Generate unified diffs between two text files or strings."""

from __future__ import annotations

import argparse
import difflib
from pathlib import Path


def unified_diff_text(old: str, new: str, fromfile: str = "before", tofile: str = "after") -> str:
    """Return a unified diff string comparing `old` and `new` text."""
    diff = difflib.unified_diff(
        old.splitlines(keepends=True),
        new.splitlines(keepends=True),
        fromfile=fromfile,
        tofile=tofile,
    )
    return "".join(diff)


def main() -> None:
    parser = argparse.ArgumentParser(description="Print unified diff between two files")
    parser.add_argument("old_file", type=Path)
    parser.add_argument("new_file", type=Path)
    args = parser.parse_args()

    diff = unified_diff_text(
        args.old_file.read_text(encoding="utf-8"),
        args.new_file.read_text(encoding="utf-8"),
        fromfile=str(args.old_file),
        tofile=str(args.new_file),
    )
    print(diff or "Files are identical.", end="" if diff else "\n")


if __name__ == "__main__":
    main()
