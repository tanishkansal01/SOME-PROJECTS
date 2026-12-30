"""Simple CLI calculator supporting basic arithmetic and history."""

from __future__ import annotations

import operator
from typing import Callable

OPERATIONS: dict[str, Callable[[float, float], float]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "%": operator.mod,
    "**": operator.pow,
}


def calculate(left: float, op: str, right: float) -> float:
    """Evaluate a binary arithmetic operation."""
    if op not in OPERATIONS:
        supported = ", ".join(OPERATIONS)
        raise ValueError(f"Unsupported operator '{op}'. Choose from: {supported}")
    if op in {"/", "%"} and right == 0:
        raise ZeroDivisionError("Cannot divide or take modulo by zero.")
    return OPERATIONS[op](left, right)


def format_result(value: float) -> str:
    """Format whole floats cleanly without trailing decimals."""
    return str(int(value)) if value.is_integer() else f"{value:.6g}"


def run_cli() -> None:
    """Run the interactive calculator loop."""
    history: list[str] = []
    print("CLI Calculator (type 'history' to view past results, 'q' to quit)")
    print("Format: <number> <operator> <number>  (operators: + - * / % **)")

    while True:
        raw = input("\n> ").strip()
        if not raw:
            continue
        if raw.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break
        if raw.lower() == "history":
            if not history:
                print("No calculations yet.")
            else:
                for entry in history:
                    print(f"  {entry}")
            continue

        parts = raw.split()
        if len(parts) != 3:
            print("Please use format: <number> <operator> <number>")
            continue

        try:
            left = float(parts[0])
            op = parts[1]
            right = float(parts[2])
            result = calculate(left, op, right)
            formatted = f"{format_result(left)} {op} {format_result(right)} = {format_result(result)}"
            history.append(formatted)
            print(formatted)
        except (ValueError, ZeroDivisionError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    run_cli()
