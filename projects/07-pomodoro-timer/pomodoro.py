"""Terminal Pomodoro timer with configurable work and break intervals."""

from __future__ import annotations

import argparse
import time


def format_mmss(total_seconds: int) -> str:
    """Format a duration in seconds as MM:SS."""
    seconds = max(0, int(total_seconds))
    minutes, rem = divmod(seconds, 60)
    return f"{minutes:02d}:{rem:02d}"


def run_countdown(label: str, seconds: int) -> None:
    """Display a live terminal countdown."""
    for remaining in range(seconds, -1, -1):
        print(f"\r{label}: {format_mmss(remaining)}", end="", flush=True)
        if remaining > 0:
            time.sleep(1)
    print(f"\r{label}: Done!        ")


def run_pomodoro(work_minutes: float = 25, break_minutes: float = 5, cycles: int = 1) -> None:
    """Run one or more Pomodoro focus/break cycles."""
    work_seconds = max(1, int(round(work_minutes * 60)))
    break_seconds = max(1, int(round(break_minutes * 60)))
    for cycle in range(1, cycles + 1):
        print(f"\nCycle {cycle}/{cycles}")
        run_countdown("Focus", work_seconds)
        if cycle < cycles or break_minutes > 0:
            run_countdown("Break", break_seconds)


def main() -> None:
    parser = argparse.ArgumentParser(description="Terminal Pomodoro Timer")
    parser.add_argument("-w", "--work", type=float, default=25, help="Focus duration in minutes")
    parser.add_argument("-b", "--break-min", type=float, default=5, help="Break duration in minutes")
    parser.add_argument("-c", "--cycles", type=int, default=1, help="Number of cycles")
    args = parser.parse_args()

    try:
        run_pomodoro(args.work, args.break_min, max(1, args.cycles))
    except KeyboardInterrupt:
        print("\nTimer stopped.")


if __name__ == "__main__":
    main()
