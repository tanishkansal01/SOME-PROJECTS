"""URL percent-encoding and decoding CLI."""

from __future__ import annotations

import argparse
from urllib.parse import quote, unquote


def url_encode(text: str) -> str:
    """Percent-encode text for safe use in URLs."""
    return quote(text, safe="")


def url_decode(text: str) -> str:
    """Decode percent-encoded URL text."""
    return unquote(text)


def main() -> None:
    parser = argparse.ArgumentParser(description="URL percent encode/decode CLI")
    parser.add_argument("mode", choices=["encode", "decode"])
    parser.add_argument("text")
    args = parser.parse_args()
    print(url_encode(args.text) if args.mode == "encode" else url_decode(args.text))


if __name__ == "__main__":
    main()
