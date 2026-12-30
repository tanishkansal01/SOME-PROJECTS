"""Descriptive statistics calculator CLI (min, max, mean, median, stdev)."""

from __future__ import annotations

import argparse
import statistics


def compute_stats(values: list[float]) -> dict[str, float]:
    """Compute basic descriptive statistics for a non-empty list of numbers."""
    if not values:
        raise ValueError("At least one numeric value is required.")
    return {
        "count": float(len(values)),
        "min": min(values),
        "max": max(values),
        "sum": sum(values),
        "mean": round(statistics.mean(values), 4),
        "median": round(statistics.median(values), 4),
        "stdev": round(statistics.stdev(values), 4) if len(values) > 1 else 0.0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute summary statistics for numbers")
    parser.add_argument("numbers", nargs="+", type=float, help="Space-separated numbers")
    args = parser.parse_args()

    stats = compute_stats(args.numbers)
    for key, val in stats.items():
        formatted = str(int(val)) if key == "count" else f"{val:g}"
        print(f"{key:<8}: {formatted}")


if __name__ == "__main__":
    main()
