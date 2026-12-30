"""Summarize log files by severity level and count repeated messages."""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

LEVEL_RE = re.compile(r"\b(DEBUG|INFO|WARNING|WARN|ERROR|CRITICAL)\b")


def summarize_logs(content: str) -> dict[str, object]:
    """Count log severity occurrences and collect ERROR/CRITICAL lines."""
    counts: Counter[str] = Counter()
    errors: list[str] = []

    for line in content.splitlines():
        match = LEVEL_RE.search(line)
        if not match:
            continue
        level = "WARNING" if match.group(1) == "WARN" else match.group(1)
        counts[level] += 1
        if level in {"ERROR", "CRITICAL"}:
            errors.append(line.strip())

    return {
        "total_lines": len(content.splitlines()),
        "levels": dict(counts),
        "error_count": counts["ERROR"] + counts["CRITICAL"],
        "errors": errors,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize log file by level")
    parser.add_argument("file", type=Path, help="Path to log file")
    parser.add_argument("--show-errors", action="store_true", help="Print ERROR/CRITICAL lines")
    args = parser.parse_args()

    summary = summarize_logs(args.file.read_text(encoding="utf-8"))
    print(f"Total lines: {summary['total_lines']}")
    print("By level:")
    levels: dict[str, int] = summary["levels"]  # type: ignore[assignment]
    for level, count in sorted(levels.items()):
        print(f"  {level:<10} {count}")
    if args.show_errors:
        print("\nErrors:")
        for err in summary["errors"]:
            print(f"  {err}")


if __name__ == "__main__":
    main()
