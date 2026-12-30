"""JSON validator, pretty-printer, and minifier CLI."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def format_json(raw: str, indent: int | None = 2, sort_keys: bool = False) -> str:
    """Parse and re-serialize a JSON string."""
    parsed = json.loads(raw)
    if indent is None:
        return json.dumps(parsed, separators=(",", ":"), sort_keys=sort_keys)
    return json.dumps(parsed, indent=indent, sort_keys=sort_keys)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate, format, or minify JSON")
    parser.add_argument("file", type=Path, help="Path to JSON file")
    parser.add_argument("--indent", type=int, default=2, help="Indentation spaces (default: 2)")
    parser.add_argument("--minify", action="store_true", help="Output compact minified JSON")
    parser.add_argument("--sort-keys", action="store_true", help="Sort object keys alphabetically")
    args = parser.parse_args()

    try:
        raw = args.file.read_text(encoding="utf-8")
        indent = None if args.minify else max(0, args.indent)
        print(format_json(raw, indent=indent, sort_keys=args.sort_keys))
    except (json.JSONDecodeError, OSError) as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
