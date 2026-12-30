"""CLI Hangman word guessing game."""

from __future__ import annotations

import random

WORDS: tuple[str, ...] = (
    "python",
    "terminal",
    "algorithm",
    "function",
    "compiler",
    "variable",
    "database",
    "keyboard",
)


def mask_word(word: str, guessed: set[str]) -> str:
    """Return the word with unguessed letters replaced by underscores."""
    return " ".join(ch if ch in guessed else "_" for ch in word)


def is_won(word: str, guessed: set[str]) -> bool:
    """Return True if all unique letters in `word` have been guessed."""
    return all(ch in guessed for ch in word)


def play(max_lives: int = 6) -> None:
    secret = random.choice(WORDS)
    guessed: set[str] = set()
    wrong: list[str] = []
    lives = max_lives

    print("Hangman! Guess one letter at a time.")
    while lives > 0:
        print(f"\nWord: {mask_word(secret, guessed)}   Lives: {lives}   Wrong: {', '.join(wrong) or '-'}")
        raw = input("Guess a letter: ").strip().lower()
        if len(raw) != 1 or not raw.isalpha():
            print("Enter a single alphabet letter.")
            continue
        if raw in guessed or raw in wrong:
            print("You already guessed that letter.")
            continue

        if raw in secret:
            guessed.add(raw)
            if is_won(secret, guessed):
                print(f"\nYou won! The word was '{secret}'.")
                return
        else:
            wrong.append(raw)
            lives -= 1

    print(f"\nGame over! The word was '{secret}'.")


if __name__ == "__main__":
    play()
