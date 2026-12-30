"""Calculate exact day, week, and approximate month difference between dates."""

from __future__ import annotations

import argparse
from datetime import date


def date_diff(start_iso: str, end_iso: str) -> dict[str, int]:
    """Return signed day count and unsigned week/day breakdown between ISO dates."""
    start = date.fromisoformat(start_iso.strip())
    end = date.fromisoformat(end_iso.strip())
    delta = (end - start).days
    abs_days = abs(delta)
    weeks, rem_days = divmod(abs_days, 7)
    return {
        "days": delta,
        "abs_days": abs_days,
        "weeks": weeks,
        "remaining_days": rem_days,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Date difference calculator (YYYY-MM-DD)")
    parser.add_argument("start", help="Start date (YYYY-MM-DD)")
    parser.add_argument("end", nargs="?", default=date.today().isoformat(), help="End date (default: today)")
    args = parser.parse_args()

    try:
        diff = date_diff(args.start, args.end)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    print(f"Days : {diff['days']} ({diff['weeks']} week(s) and {diff['remaining_days']} day(s))")


if __name__ == "__main__":
    main()
