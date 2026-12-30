"""Print month calendars and check leap years."""

from __future__ import annotations

import argparse
import calendar


def is_leap_year(year: int) -> bool:
    """Return True if `year` is a Gregorian leap year."""
    return calendar.isleap(year)


def render_month(year: int, month: int) -> str:
    """Return a formatted calendar string for a given year and month."""
    if not 1 <= month <= 12:
        raise ValueError("Month must be between 1 and 12.")
    return calendar.month(year, month).rstrip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Calendar and leap year CLI")
    parser.add_argument("year", type=int)
    parser.add_argument("month", type=int, nargs="?", help="Month number (1-12)")
    args = parser.parse_args()

    try:
        if args.month is None:
            status = "is" if is_leap_year(args.year) else "is NOT"
            print(f"{args.year} {status} a leap year.")
        else:
            print(render_month(args.year, args.month))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
