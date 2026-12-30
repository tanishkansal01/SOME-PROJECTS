"""Terminal number guessing game with difficulty levels."""

from __future__ import annotations

import random

DIFFICULTIES: dict[str, tuple[int, int]] = {
    "easy": (50, 10),
    "medium": (100, 7),
    "hard": (500, 9),
}


def evaluate_guess(guess: int, target: int) -> str:
    """Compare a guess against the target number."""
    if guess < target:
        return "low"
    if guess > target:
        return "high"
    return "correct"


def play() -> None:
    """Run one interactive session of the guessing game."""
    print("Number Guessing Game")
    print("Difficulties: easy (1-50, 10 tries), medium (1-100, 7 tries), hard (1-500, 9 tries)")
    level = input("Choose difficulty [medium]: ").strip().lower() or "medium"
    if level not in DIFFICULTIES:
        print(f"Unknown difficulty '{level}', defaulting to medium.")
        level = "medium"

    upper, max_attempts = DIFFICULTIES[level]
    target = random.randint(1, upper)
    print(f"\nI'm thinking of a number between 1 and {upper}. You have {max_attempts} attempts.")

    for attempt in range(1, max_attempts + 1):
        raw = input(f"Attempt {attempt}/{max_attempts}: ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Please enter a valid integer.")
            continue

        result = evaluate_guess(guess, target)
        if result == "correct":
            print(f"You got it in {attempt} attempt(s)! The number was {target}.")
            return
        print(f"Too {result}!")

    print(f"Out of attempts! The number was {target}.")


if __name__ == "__main__":
    play()
