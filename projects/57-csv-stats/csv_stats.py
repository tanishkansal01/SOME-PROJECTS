"""Compute numeric summary stats for a chosen column of a CSV file."""

from __future__ import annotations

import argparse
import csv
import io
import statistics
from pathlib import Path


def summarize_column(csv_text: str, column: str) -> dict[str, float]:
    """Compute count, min, max, sum, and mean for a numeric CSV column."""
    reader = csv.DictReader(io.StringIO(csv_text))
    values: list[float] = []
    for row in reader:
        raw = row.get(column)
        if raw is not None and raw.strip():
            values.append(float(raw.strip()))
    if not values:
        raise ValueError(f"Column '{column}' has no numeric values.")
    return {
        "count": float(len(values)),
        "min": min(values),
        "max": max(values),
        "sum": round(sum(values), 4),
        "mean": round(statistics.mean(values), 4),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize a numeric CSV column")
    parser.add_argument("file", type=Path, help="Input CSV file")
    parser.add_argument("column", help="Column header name")
    args = parser.parse_args()

    try:
        stats = summarize_column(args.file.read_text(encoding="utf-8"), args.column)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    for key, val in stats.items():
        print(f"{key:<6}: {int(val) if key == 'count' else f'{val:g}'}")


if __name__ == "__main__":
    main()
