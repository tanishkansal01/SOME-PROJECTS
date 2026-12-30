"""Calculate tip amount, total bill, and per-person split."""

from __future__ import annotations

import argparse


def split_bill(subtotal: float, tip_percent: float = 10.0, people: int = 1) -> dict[str, float]:
    """Compute tip, total, and per-person share rounded to 2 decimal places."""
    if subtotal < 0:
        raise ValueError("Subtotal cannot be negative.")
    if tip_percent < 0:
        raise ValueError("Tip percentage cannot be negative.")
    if people < 1:
        raise ValueError("Number of people must be at least 1.")

    tip_amount = round(subtotal * tip_percent / 100.0, 2)
    total = round(subtotal + tip_amount, 2)
    per_person = round(total / people, 2)
    return {
        "subtotal": round(subtotal, 2),
        "tip": tip_amount,
        "total": total,
        "per_person": per_person,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Bill and tip splitter CLI")
    parser.add_argument("subtotal", type=float, help="Bill subtotal")
    parser.add_argument("-t", "--tip", type=float, default=10.0, help="Tip percentage (default: 10)")
    parser.add_argument("-p", "--people", type=int, default=1, help="Number of people splitting")
    args = parser.parse_args()

    try:
        res = split_bill(args.subtotal, args.tip, args.people)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    print(f"Subtotal  : {res['subtotal']:.2f}")
    print(f"Tip ({args.tip:g}%) : {res['tip']:.2f}")
    print(f"Total     : {res['total']:.2f}")
    print(f"Per person: {res['per_person']:.2f}")


if __name__ == "__main__":
    main()
