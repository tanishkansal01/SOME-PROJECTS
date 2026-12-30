"""CLI Rock-Paper-Scissors game against the computer."""

from __future__ import annotations

import random

CHOICES: tuple[str, ...] = ("rock", "paper", "scissors")
BEATS: dict[str, str] = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def decide_winner(player: str, computer: str) -> str:
    """Return 'player', 'computer', or 'draw'."""
    p, c = player.lower(), computer.lower()
    if p not in CHOICES or c not in CHOICES:
        raise ValueError("Choice must be rock, paper, or scissors.")
    if p == c:
        return "draw"
    return "player" if BEATS[p] == c else "computer"


def play() -> None:
    print("Rock-Paper-Scissors (type 'q' to quit)")
    score = {"player": 0, "computer": 0, "draw": 0}
    while True:
        raw = input("\nChoose rock, paper, or scissors: ").strip().lower()
        if raw in {"q", "quit", "exit"}:
            break
        if raw not in CHOICES:
            print("Invalid choice. Try rock, paper, or scissors.")
            continue
        comp = random.choice(CHOICES)
        outcome = decide_winner(raw, comp)
        score[outcome] += 1
        print(f"Computer chose {comp} -> {outcome.upper()}!")
    print(f"\nFinal Score — You: {score['player']} | Computer: {score['computer']} | Draws: {score['draw']}")


if __name__ == "__main__":
    play()
