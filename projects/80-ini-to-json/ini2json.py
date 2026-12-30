"""Convert INI configuration files into JSON."""

from __future__ import annotations

import argparse
import configparser
import json
from pathlib import Path


def ini_to_dict(ini_text: str) -> dict[str, dict[str, str]]:
    """Parse INI text into a nested dictionary."""
    parser = configparser.ConfigParser()
    parser.optionxform = str  # preserve key casing
    parser.read_string(ini_text)
    return {section: dict(parser[section]) for section in parser.sections()}


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert INI file to JSON")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    data = ini_to_dict(args.file.read_text(encoding="utf-8"))
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
