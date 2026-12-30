"""Loan EMI (Equated Monthly Installment) calculator CLI."""

from __future__ import annotations

import argparse


def calculate_emi(principal: float, annual_rate_pct: float, months: int) -> dict[str, float]:
    """Compute monthly EMI, total payment, and total interest for a loan."""
    if principal <= 0 or annual_rate_pct < 0 or months < 1:
        raise ValueError("Principal > 0, rate >= 0, and months >= 1 are required.")
    monthly_rate = (annual_rate_pct / 100.0) / 12.0
    if monthly_rate == 0:
        emi = principal / months
    else:
        factor = (1.0 + monthly_rate) ** months
        emi = principal * monthly_rate * factor / (factor - 1.0)
    total_payment = emi * months
    return {
        "emi": round(emi, 2),
        "total_payment": round(total_payment, 2),
        "total_interest": round(total_payment - principal, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Loan EMI calculator")
    parser.add_argument("principal", type=float)
    parser.add_argument("rate", type=float, help="Annual interest rate (%)")
    parser.add_argument("months", type=int, help="Loan tenure in months")
    args = parser.parse_args()

    try:
        res = calculate_emi(args.principal, args.rate, args.months)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    print(f"Monthly EMI    : {res['emi']:.2f}")
    print(f"Total Interest : {res['total_interest']:.2f}")
    print(f"Total Payment  : {res['total_payment']:.2f}")


if __name__ == "__main__":
    main()
