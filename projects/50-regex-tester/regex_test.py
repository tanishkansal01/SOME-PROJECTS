"""Test regular expressions against input text and display match spans."""

from __future__ import annotations

import argparse
import re


def find_matches(pattern: str, text: str, ignore_case: bool = False) -> list[dict[str, object]]:
    """Return all matches for `pattern` in `text` with start/end indices and groups."""
    flags = re.IGNORECASE if ignore_case else 0
    compiled = re.compile(pattern, flags)
    return [
        {"match": m.group(0), "span": m.span(), "groups": m.groups()}
        for m in compiled.finditer(text)
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Test a regex pattern against text")
    parser.add_argument("pattern", help="Regular expression pattern")
    parser.add_argument("text", help="Input string to search")
    parser.add_argument("-i", "--ignore-case", action="store_true")
    args = parser.parse_args()

    try:
        matches = find_matches(args.pattern, args.text, args.ignore_case)
    except re.error as exc:
        raise SystemExit(f"Regex error: {exc}") from exc

    if not matches:
        print("No matches found.")
        return
    for idx, item in enumerate(matches, start=1):
        print(f"#{idx} {item['match']!r} at {item['span']} groups={item['groups']}")


if __name__ == "__main__":
    main()
