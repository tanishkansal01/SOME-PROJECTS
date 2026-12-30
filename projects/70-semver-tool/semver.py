"""Parse and compare Semantic Versioning (MAJOR.MINOR.PATCH) strings."""

from __future__ import annotations

import argparse
import re

SEMVER_RE = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")


def parse_semver(version: str) -> tuple[int, int, int]:
    """Parse a SemVer string like '1.2.3' or 'v1.2.3' into an integer tuple."""
    match = SEMVER_RE.match(version.strip())
    if not match:
        raise ValueError(f"Invalid SemVer string '{version}'. Use MAJOR.MINOR.PATCH.")
    return int(match.group(1)), int(match.group(2)), int(match.group(3))


def compare_semver(left: str, right: str) -> int:
    """Return -1 if left < right, 0 if equal, or 1 if left > right."""
    lv = parse_semver(left)
    rv = parse_semver(right)
    return (lv > rv) - (lv < rv)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare two Semantic Version strings")
    parser.add_argument("left")
    parser.add_argument("right")
    args = parser.parse_args()

    try:
        cmp_val = compare_semver(args.left, args.right)
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc

    symbol = "<" if cmp_val < 0 else (">" if cmp_val > 0 else "==")
    print(f"{args.left} {symbol} {args.right}")


if __name__ == "__main__":
    main()
