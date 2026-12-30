"""Generate a Markdown Table of Contents from heading lines."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def slugify(title: str) -> str:
    """Convert a Markdown heading title into a GitHub-style anchor slug."""
    cleaned = re.sub(r"[^\w\s-]", "", title.lower()).strip()
    return re.sub(r"[\s]+", "-", cleaned)


def generate_toc(markdown: str, min_level: int = 2, max_level: int = 4) -> str:
    """Build a nested Markdown bullet list TOC ignoring fenced code blocks."""
    lines: list[str] = []
    in_code_block = False

    for raw_line in markdown.splitlines():
        if raw_line.strip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue

        match = HEADING_RE.match(raw_line)
        if not match:
            continue
        level = len(match.group(1))
        if not (min_level <= level <= max_level):
            continue
        title = match.group(2).strip()
        indent = "  " * (level - min_level)
        lines.append(f"{indent}- [{title}](#{slugify(title)})")

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a Markdown Table of Contents")
    parser.add_argument("file", type=Path, help="Path to Markdown file")
    parser.add_argument("--min-level", type=int, default=2, help="Minimum heading level")
    parser.add_argument("--max-level", type=int, default=4, help="Maximum heading level")
    args = parser.parse_args()

    content = args.file.read_text(encoding="utf-8")
    print(generate_toc(content, args.min_level, args.max_level))


if __name__ == "__main__":
    main()
