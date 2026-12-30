"""CLI dice roller supporting standard RPG notation (e.g. 2d6+3)."""

from __future__ import annotations

import argparse
import random
import re

DICE_RE = re.compile(r"^\s*(\d*)d(\d+)([+-]\d+)?\s*$", re.IGNORECASE)


def parse_notation(notation: str) -> tuple[int, int, int]:
    """Parse dice notation into (count, sides, modifier)."""
    match = DICE_RE.match(notation)
    if not match:
        raise ValueError(f"Invalid dice notation '{notation}'. Try e.g. 2d6, d20, 3d8+2.")
    count = int(match.group(1)) if match.group(1) else 1
    sides = int(match.group(2))
    modifier = int(match.group(3)) if match.group(3) else 0
    if count < 1 or sides < 2:
        raise ValueError("Dice count must be >= 1 and sides must be >= 2.")
    return count, sides, modifier


def roll_dice(notation: str, rng: random.Random | None = None) -> dict[str, object]:
    """Roll dice according to notation and return breakdown."""
    count, sides, modifier = parse_notation(notation)
    roller = rng or random.Random()
    rolls = [roller.randint(1, sides) for _ in range(count)]
    return {
        "notation": notation.strip().lower(),
        "rolls": rolls,
        "modifier": modifier,
        "total": sum(rolls) + modifier,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Roll dice using RPG notation")
    parser.add_argument("notation", nargs="+", help="One or more dice expressions (e.g. 2d6+1 d20)")
    args = parser.parse_args()

    try:
        for expr in args.notation:
            result = roll_dice(expr)
            rolls_str = ", ".join(str(r) for r in result["rolls"])
            mod = result["modifier"]
            mod_str = f" {mod:+d}" if mod else ""
            print(f"{result['notation']}: [{rolls_str}]{mod_str} = {result['total']}")
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
