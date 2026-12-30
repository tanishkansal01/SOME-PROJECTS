"""Validate and explain standard 5-field cron expressions."""

from __future__ import annotations

import argparse

FIELD_NAMES: tuple[str, ...] = ("minute", "hour", "day_of_month", "month", "day_of_week")


def _describe_field(value: str, label: str) -> str:
    if value == "*":
        return f"every {label}"
    if value.startswith("*/"):
        return f"every {value[2:]} {label}(s)"
    return f"{label} {value}"


def explain_cron(expression: str) -> dict[str, str]:
    """Split a 5-field cron string into labeled descriptions."""
    parts = expression.strip().split()
    if len(parts) != 5:
        raise ValueError("Cron expression must have exactly 5 fields.")
    return {
        field: _describe_field(val, field.replace("_", " "))
        for field, val in zip(FIELD_NAMES, parts)
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Explain a 5-field cron expression")
    parser.add_argument("expression", help='Cron string in quotes, e.g. "*/15 * * * *"')
    args = parser.parse_args()

    try:
        details = explain_cron(args.expression)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    for field, desc in details.items():
        print(f"{field:<14}: {desc}")


if __name__ == "__main__":
    main()
