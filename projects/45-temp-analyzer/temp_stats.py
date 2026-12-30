"""Analyze temperature readings and report range, average, and extremes."""

from __future__ import annotations

import argparse
import csv
import io
import statistics
from pathlib import Path


def analyze_temperatures(csv_text: str, column: str = "temp") -> dict[str, float]:
    """Read numeric temperatures from CSV text and summarize them."""
    reader = csv.DictReader(io.StringIO(csv_text))
    temps: list[float] = []
    for row in reader:
        raw = row.get(column)
        if raw is not None and raw.strip():
            temps.append(float(raw.strip()))
    if not temps:
        raise ValueError(f"No numeric values found in column '{column}'.")
    return {
        "count": float(len(temps)),
        "min": min(temps),
        "max": max(temps),
        "range": round(max(temps) - min(temps), 2),
        "mean": round(statistics.mean(temps), 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze temperature readings from CSV")
    parser.add_argument("file", type=Path, help="Path to CSV file")
    parser.add_argument("--column", default="temp", help="Column name containing temperatures")
    args = parser.parse_args()

    try:
        stats = analyze_temperatures(args.file.read_text(encoding="utf-8"), args.column)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    for key, val in stats.items():
        print(f"{key:<6}: {int(val) if key == 'count' else f'{val:g}'}")


if __name__ == "__main__":
    main()
