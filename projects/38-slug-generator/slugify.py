"""Convert titles or arbitrary text into clean URL-friendly slugs."""

from __future__ import annotations

import argparse
import re
import unicodedata

SEPARATOR_RE = re.compile(r"[^a-z0-9]+")


def make_slug(text: str, separator: str = "-") -> str:
    """Normalize unicode text and return a lowercase URL-safe slug."""
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    cleaned = SEPARATOR_RE.sub(separator, normalized.lower())
    return cleaned.strip(separator)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a URL-friendly slug")
    parser.add_argument("text", help="Title or phrase to slugify")
    parser.add_argument("-s", "--sep", default="-", help="Separator character (default: '-')")
    args = parser.parse_args()
    print(make_slug(args.text, args.sep))


if __name__ == "__main__":
    main()
