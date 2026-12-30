"""Flatten nested JSON objects into dot-separated key paths."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def flatten_json(obj: Any, prefix: str = "", sep: str = ".") -> dict[str, Any]:
    """Recursively flatten nested dicts/lists into a single-level mapping."""
    out: dict[str, Any] = {}
    if isinstance(obj, dict):
        for key, val in obj.items():
            full_key = f"{prefix}{sep}{key}" if prefix else str(key)
            out.update(flatten_json(val, full_key, sep))
    elif isinstance(obj, list):
        for idx, val in enumerate(obj):
            full_key = f"{prefix}{sep}{idx}" if prefix else str(idx)
            out.update(flatten_json(val, full_key, sep))
    else:
        out[prefix] = obj
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Flatten nested JSON keys")
    parser.add_argument("file", type=Path, help="Path to JSON file")
    parser.add_argument("--sep", default=".", help="Path separator (default: '.')")
    args = parser.parse_args()

    data = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(flatten_json(data, sep=args.sep), indent=2))


if __name__ == "__main__":
    main()
