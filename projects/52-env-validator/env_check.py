"""Parse and validate simple .env files."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def parse_env(content: str) -> tuple[dict[str, str], list[str]]:
    """Parse KEY=VALUE pairs and return (variables, error_messages)."""
    variables: dict[str, str] = {}
    errors: list[str] = []

    for lineno, raw in enumerate(content.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            errors.append(f"Line {lineno}: missing '=' delimiter")
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if not KEY_RE.match(key):
            errors.append(f"Line {lineno}: invalid variable name '{key}'")
            continue
        cleaned = value.strip()
        if len(cleaned) >= 2 and cleaned[0] == cleaned[-1] and cleaned[0] in {'"', "'"}:
            cleaned = cleaned[1:-1]
        variables[key] = cleaned

    return variables, errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a .env file")
    parser.add_argument("file", type=Path, help="Path to .env file")
    args = parser.parse_args()

    variables, errors = parse_env(args.file.read_text(encoding="utf-8"))
    print(f"Parsed {len(variables)} variable(s).")
    if errors:
        print("Errors:")
        for err in errors:
            print(f"  - {err}")
        raise SystemExit(1)
    print("OK — no syntax errors found.")


if __name__ == "__main__":
    main()
