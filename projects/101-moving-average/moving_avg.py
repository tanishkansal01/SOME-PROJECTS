"""Calculate simple moving averages over a numeric sequence."""

from __future__ import annotations

import argparse


def moving_average(values: list[float], window: int) -> list[float]:
    """Return sliding-window simple moving averages of size `window`."""
    if window < 1:
        raise ValueError("Window size must be at least 1.")
    if window > len(values):
        raise ValueError("Window size cannot exceed number of values.")
    window_sum = sum(values[:window])
    result = [round(window_sum / window, 4)]
    for i in range(window, len(values)):
        window_sum += values[i] - values[i - window]
        result.append(round(window_sum / window, 4))
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute simple moving averages")
    parser.add_argument("-w", "--window", type=int, default=3)
    parser.add_argument("values", nargs="+", type=float)
    args = parser.parse_args()

    try:
        print(" ".join(f"{v:g}" for v in moving_average(args.values, args.window)))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
