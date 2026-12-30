"""Validate basic email address syntax from the command line."""

from __future__ import annotations

import argparse
import re

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$")


def is_valid_email(address: str) -> bool:
    """Return True if `address` matches standard basic email syntax."""
    text = address.strip()
    if not text or ".." in text or len(text) > 254:
        return False
    return bool(EMAIL_RE.match(text))


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate email address format")
    parser.add_argument("emails", nargs="+", help="One or more email addresses")
    args = parser.parse_args()

    for addr in args.emails:
        status = "VALID" if is_valid_email(addr) else "INVALID"
        print(f"{addr}: {status}")


if __name__ == "__main__":
    main()
