"""CLI expense tracker with category summaries and JSON storage."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any

DEFAULT_FILE = Path("expenses.json")


def load_expenses(path: Path = DEFAULT_FILE) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_expenses(entries: list[dict[str, Any]], path: Path = DEFAULT_FILE) -> None:
    path.write_text(json.dumps(entries, indent=2), encoding="utf-8")


def add_expense(
    amount: float,
    category: str,
    note: str = "",
    path: Path = DEFAULT_FILE,
    entry_date: str | None = None,
) -> dict[str, Any]:
    """Record a new expense entry."""
    if amount <= 0:
        raise ValueError("Expense amount must be positive.")
    clean_category = category.strip().lower()
    if not clean_category:
        raise ValueError("Category cannot be empty.")

    entries = load_expenses(path)
    entry = {
        "id": max((e["id"] for e in entries), default=0) + 1,
        "date": entry_date or date.today().isoformat(),
        "amount": round(float(amount), 2),
        "category": clean_category,
        "note": note.strip(),
    }
    entries.append(entry)
    save_expenses(entries, path)
    return entry


def summarize_by_category(entries: list[dict[str, Any]]) -> dict[str, float]:
    """Compute total spending grouped by category."""
    totals: dict[str, float] = defaultdict(float)
    for entry in entries:
        totals[entry["category"]] += float(entry["amount"])
    return {k: round(v, 2) for k, v in sorted(totals.items())}


def main() -> None:
    parser = argparse.ArgumentParser(description="CLI Expense Tracker")
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="Path to expenses JSON file")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a new expense")
    add_p.add_argument("amount", type=float, help="Amount spent")
    add_p.add_argument("category", help="Category (e.g. food, travel, bills)")
    add_p.add_argument("-n", "--note", default="", help="Optional description")

    sub.add_parser("list", help="List recorded expenses")
    sub.add_parser("summary", help="Show totals by category")
    args = parser.parse_args()

    try:
        if args.command == "add":
            entry = add_expense(args.amount, args.category, args.note, args.file)
            print(f"Added #{entry['id']}: {entry['amount']:.2f} [{entry['category']}] {entry['note']}".rstrip())
        elif args.command == "list":
            entries = load_expenses(args.file)
            if not entries:
                print("No expenses recorded.")
                return
            for e in entries:
                note = f" - {e['note']}" if e["note"] else ""
                print(f"#{e['id']} {e['date']}  {e['amount']:>8.2f}  [{e['category']}]{note}")
        elif args.command == "summary":
            entries = load_expenses(args.file)
            totals = summarize_by_category(entries)
            if not totals:
                print("No expenses recorded.")
                return
            grand_total = sum(totals.values())
            for category, total in totals.items():
                print(f"{category:<15} {total:>10.2f}")
            print("-" * 26)
            print(f"{'TOTAL':<15} {grand_total:>10.2f}")
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
