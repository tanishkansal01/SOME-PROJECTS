"""Compound interest calculator CLI."""

from __future__ import annotations

import argparse


def compound_interest(
    principal: float,
    annual_rate_pct: float,
    years: float,
    compounds_per_year: int = 12,
) -> dict[str, float]:
    """Return final amount and total interest earned."""
    if principal < 0 or annual_rate_pct < 0 or years < 0 or compounds_per_year < 1:
        raise ValueError("Inputs must be non-negative and compounding frequency >= 1.")
    rate = annual_rate_pct / 100.0
    amount = principal * (1.0 + rate / compounds_per_year) ** (compounds_per_year * years)
    return {
        "principal": round(principal, 2),
        "amount": round(amount, 2),
        "interest": round(amount - principal, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compound interest calculator")
    parser.add_argument("principal", type=float)
    parser.add_argument("rate", type=float, help="Annual interest rate (%)")
    parser.add_argument("years", type=float)
    parser.add_argument("-n", "--compounds", type=int, default=12, help="Compounds per year")
    args = parser.parse_args()

    try:
        res = compound_interest(args.principal, args.rate, args.years, args.compounds)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    print(f"Principal : {res['principal']:.2f}")
    print(f"Interest  : {res['interest']:.2f}")
    print(f"Amount    : {res['amount']:.2f}")


if __name__ == "__main__":
    main()
