"""Convert CSV files or text into JSON arrays."""

from __future__ import annotations

import argparse
import csv
import io
import json
from pathlib import Path


def csv_to_json(csv_text: str, indent: int = 2) -> str:
    """Convert CSV content with a header row to a JSON array string."""
    reader = csv.DictReader(io.StringIO(csv_text))
    rows = list(reader)
    return json.dumps(rows, indent=indent)


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert CSV file to JSON")
    parser.add_argument("input", type=Path, help="Input CSV file path")
    parser.add_argument("-o", "--output", type=Path, help="Optional output JSON file path")
    parser.add_argument("--indent", type=int, default=2, help="JSON indentation spaces")
    args = parser.parse_args()

    result = csv_to_json(args.input.read_text(encoding="utf-8"), indent=max(0, args.indent))
    if args.output:
        args.output.write_text(result + "\n", encoding="utf-8")
        print(f"Wrote JSON to {args.output}")
    else:
        print(result)


if __name__ == "__main__":
    main()
