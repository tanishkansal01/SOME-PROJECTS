"""Convert CSV text or files into GitHub-flavored Markdown tables."""

from __future__ import annotations

import argparse
import csv
import io
from pathlib import Path


def csv_to_markdown(csv_text: str) -> str:
    """Convert CSV content with a header row into a Markdown table."""
    rows = list(csv.reader(io.StringIO(csv_text)))
    if not rows:
        return ""
    header = rows[0]
    sep = ["---"] * len(header)
    lines = [
        "| " + " | ".join(cell.strip() for cell in header) + " |",
        "| " + " | ".join(sep) + " |",
    ]
    for row in rows[1:]:
        padded = row + [""] * (len(header) - len(row))
        lines.append("| " + " | ".join(cell.strip() for cell in padded[: len(header)]) + " |")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert CSV file to a Markdown table")
    parser.add_argument("file", type=Path, help="Input CSV file")
    args = parser.parse_args()
    print(csv_to_markdown(args.file.read_text(encoding="utf-8")))


if __name__ == "__main__":
    main()
