"""Interactive Morse code practice quiz."""

from __future__ import annotations

import random

MORSE_LETTERS: dict[str, str] = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
}


def generate_questions(count: int = 5, rng: random.Random | None = None) -> list[tuple[str, str]]:
    """Return a list of (morse_code, letter) pairs."""
    if count < 1:
        raise ValueError("Question count must be at least 1.")
    roller = rng or random.Random()
    items = list(MORSE_LETTERS.items())
    return [(code, letter) for letter, code in roller.choices(items, k=count)]


def check_letter(expected: str, given: str) -> bool:
    """Compare guessed letter case-insensitively."""
    return expected.strip().upper() == given.strip().upper()


def play(rounds: int = 5) -> None:
    score = 0
    print("Morse Code Quiz! Identify each letter.\n")
    for idx, (code, letter) in enumerate(generate_questions(rounds), start=1):
        guess = input(f"Q{idx}: {code} -> ")
        if check_letter(letter, guess):
            print("Correct!")
            score += 1
        else:
            print(f"Wrong (answer: {letter})")
    print(f"\nScore: {score}/{rounds}")


if __name__ == "__main__":
    play()
