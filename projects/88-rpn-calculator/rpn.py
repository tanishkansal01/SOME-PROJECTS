"""Evaluate Reverse Polish Notation (postfix) arithmetic expressions."""

from __future__ import annotations

import argparse
import operator
from typing import Callable

OPS: dict[str, Callable[[float, float], float]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def eval_rpn(expression: str) -> float:
    """Evaluate a space-separated postfix expression (e.g. '3 4 + 2 *')."""
    stack: list[float] = []
    for token in expression.split():
        if token in OPS:
            if len(stack) < 2:
                raise ValueError(f"Not enough operands for '{token}'.")
            right = stack.pop()
            left = stack.pop()
            if token == "/" and right == 0:
                raise ZeroDivisionError("Division by zero.")
            stack.append(OPS[token](left, right))
        else:
            stack.append(float(token))
    if len(stack) != 1:
        raise ValueError("Invalid RPN expression: leftover operands.")
    return stack[0]


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate postfix (RPN) expression")
    parser.add_argument("expression", help='Space-separated expression, e.g. "3 4 + 2 *"')
    args = parser.parse_args()
    try:
        res = eval_rpn(args.expression)
        print(int(res) if res.is_integer() else f"{res:g}")
    except (ValueError, ZeroDivisionError) as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
