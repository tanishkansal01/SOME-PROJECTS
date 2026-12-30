"""Compute linear-interpolated percentiles for numeric datasets."""

from __future__ import annotations

import argparse


def percentile(values: list[float], p: float) -> float:
    """Return the p-th percentile (0 <= p <= 100) using linear interpolation."""
    if not values:
        raise ValueError("Provide at least one value.")
    if not 0.0 <= p <= 100.0:
        raise ValueError("Percentile must be between 0 and 100.")
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    pos = (p / 100.0) * (len(ordered) - 1)
    low = int(pos)
    high = min(low + 1, len(ordered) - 1)
    weight = pos - low
    return round(ordered[low] * (1.0 - weight) + ordered[high] * weight, 4)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute p-th percentile")
    parser.add_argument("p", type=float, help="Percentile rank (0-100)")
    parser.add_argument("values", nargs="+", type=float)
    args = parser.parse_args()

    try:
        print(f"p{args.p:g}: {percentile(args.values, args.p):g}")
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
