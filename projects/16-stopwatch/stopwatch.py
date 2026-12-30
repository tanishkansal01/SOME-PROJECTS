"""Terminal stopwatch with lap tracking."""

from __future__ import annotations

import time


def format_elapsed(seconds: float) -> str:
    """Format elapsed seconds as MM:SS.cc."""
    safe = max(0.0, float(seconds))
    total_centis = int(round(safe * 100))
    centis = total_centis % 100
    total_secs = total_centis // 100
    minutes, secs = divmod(total_secs, 60)
    return f"{minutes:02d}:{secs:02d}.{centis:02d}"


def run_stopwatch() -> None:
    print("Terminal Stopwatch")
    input("Press Enter to start...")
    start = time.monotonic()
    last_lap = start
    laps: list[float] = []
    print("Press Enter to record a lap, or type 'q' then Enter to stop.")

    while True:
        cmd = input().strip().lower()
        now = time.monotonic()
        total = now - start
        lap_time = now - last_lap
        last_lap = now
        laps.append(lap_time)
        print(f"Lap {len(laps):02d}: {format_elapsed(lap_time)}  (Total: {format_elapsed(total)})")
        if cmd in {"q", "quit", "stop"}:
            print(f"\nStopped at {format_elapsed(total)} across {len(laps)} lap(s).")
            break


if __name__ == "__main__":
    run_stopwatch()
