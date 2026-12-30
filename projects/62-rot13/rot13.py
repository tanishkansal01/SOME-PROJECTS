"""ROT13 text obfuscation CLI."""

from __future__ import annotations

import argparse
import codecs


def rot13(text: str) -> str:
    """Apply the symmetric ROT13 transform to ASCII letters."""
    return codecs.encode(text, "rot_13")


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply ROT13 transform to text")
    parser.add_argument("text", help="Input string")
    args = parser.parse_args()
    print(rot13(args.text))


if __name__ == "__main__":
    main()
