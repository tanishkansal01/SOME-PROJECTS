"""Estimate how many months it takes to reach a savings goal."""

from __future__ import annotations

import argparse
import math


def months_to_goal(target: float, monthly_contribution: float, current: float = 0.0) -> int:
    """Return whole months needed to reach `target` without interest."""
    if monthly_contribution <= 0:
        raise ValueError("Monthly contribution must be positive.")
    if current >= target:
        return 0
    return math.ceil((target - current) / monthly_contribution)


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate months to reach a savings goal")
    parser.add_argument("target", type=float)
    parser.add_argument("monthly", type=float, help="Monthly deposit amount")
    parser.add_argument("--current", type=float, default=0.0, help="Starting balance")
    args = parser.parse_args()

    try:
        months = months_to_goal(args.target, args.monthly, args.current)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    years, rem = divmod(months, 12)
    print(f"Months needed: {months} ({years} year(s), {rem} month(s))")


if __name__ == "__main__":
    main()
