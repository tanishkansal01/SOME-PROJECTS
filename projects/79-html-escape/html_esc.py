"""Escape or unescape HTML entities from the command line."""

from __future__ import annotations

import argparse
import html


def escape_html(text: str) -> str:
    return html.escape(text, quote=True)


def unescape_html(text: str) -> str:
    return html.unescape(text)


def main() -> None:
    parser = argparse.ArgumentParser(description="Escape or unescape HTML entities")
    parser.add_argument("mode", choices=["escape", "unescape"])
    parser.add_argument("text")
    args = parser.parse_args()
    print(escape_html(args.text) if args.mode == "escape" else unescape_html(args.text))


if __name__ == "__main__":
    main()
