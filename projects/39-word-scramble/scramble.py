"""CLI word scramble game."""

from __future__ import annotations

import random

WORD_BANK: tuple[str, ...] = (
    "python",
    "package",
    "network",
    "builder",
    "pattern",
    "sandbox",
    "console",
    "library",
)


def scramble_word(word: str, rng: random.Random | None = None) -> str:
    """Return a shuffled permutation of `word` (different from original when possible)."""
    if len(word) < 2 or len(set(word)) == 1:
        return word
    roller = rng or random.Random()
    chars = list(word)
    for _ in range(10):
        roller.shuffle(chars)
        candidate = "".join(chars)
        if candidate != word:
            return candidate
    return word[::-1]


def play(attempts: int = 3) -> None:
    secret = random.choice(WORD_BANK)
    scrambled = scramble_word(secret)
    print(f"Unscramble this word: {scrambled}")

    for attempt in range(1, attempts + 1):
        guess = input(f"Attempt {attempt}/{attempts}: ").strip().lower()
        if guess == secret:
            print(f"Correct! The word was '{secret}'.")
            return
        print("Not quite, try again.")

    print(f"Out of tries! The word was '{secret}'.")


if __name__ == "__main__":
    play()
