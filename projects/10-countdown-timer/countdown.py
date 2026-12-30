"""Terminal countdown timer supporting HH:MM:SS or plain seconds."""

from __future__ import annotations

import argparse
import time


def parse_duration(spec: str) -> int:
    """Parse a duration string like '90', '05:30', or '01:02:03' into seconds."""
    text = spec.strip()
    if not text:
        raise ValueError("Duration cannot be empty.")
    parts = text.split(":")
    if len(parts) > 3:
        raise ValueError("Use SS, MM:SS, or HH:MM:SS format.")
    try:
        nums = [int(p) for p in parts]
    except ValueError as exc:
        raise ValueError("Duration parts must be integers.") from exc
    if any(n < 0 for n in nums):
        raise ValueError("Duration cannot be negative.")

    if len(nums) == 1:
        return nums[0]
    if len(nums) == 2:
        return nums[0] * 60 + nums[1]
    return nums[0] * 3600 + nums[1] * 60 + nums[2]


def format_hms(total_seconds: int) -> str:
    """Format seconds as HH:MM:SS."""
    secs = max(0, int(total_seconds))
    hours, rem = divmod(secs, 3600)
    minutes, seconds = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def countdown(total_seconds: int, label: str = "Time left") -> None:
    for remaining in range(total_seconds, -1, -1):
        print(f"\r{label}: {format_hms(remaining)}", end="", flush=True)
        if remaining > 0:
            time.sleep(1)
    print(f"\r{label}: Done!          ")


def main() -> None:
    parser = argparse.ArgumentParser(description="Terminal Countdown Timer")
    parser.add_argument("duration", help="Duration in SS, MM:SS, or HH:MM:SS format")
    args = parser.parse_args()
    try:
        seconds = parse_duration(args.duration)
        countdown(seconds)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc
    except KeyboardInterrupt:
        print("\nCancelled.")


if __name__ == "__main__":
    main()
