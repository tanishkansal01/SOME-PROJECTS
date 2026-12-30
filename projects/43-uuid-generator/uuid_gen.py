"""Generate random UUID v4 identifiers from the command line."""

from __future__ import annotations

import argparse
import uuid


def generate_uuids(count: int = 1, uppercase: bool = False) -> list[str]:
    """Generate `count` random UUID4 strings."""
    if count < 1:
        raise ValueError("Count must be at least 1.")
    values = [str(uuid.uuid4()) for _ in range(count)]
    return [v.upper() for v in values] if uppercase else values


def main() -> None:
    parser = argparse.ArgumentParser(description="UUID v4 Generator")
    parser.add_argument("-n", "--count", type=int, default=1, help="Number of UUIDs to generate")
    parser.add_argument("-u", "--upper", action="store_true", help="Output uppercase hex")
    args = parser.parse_args()

    try:
        for identifier in generate_uuids(args.count, args.upper):
            print(identifier)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
