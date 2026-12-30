"""Strip common Markdown syntax to produce readable plain text."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\([^)]+\)")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
EMPHASIS_RE = re.compile(r"(\*\*|__|\*|_)(.*?)\1")
HEADING_RE = re.compile(r"^#{1,6}\s+", re.MULTILINE)
BLOCKQUOTE_RE = re.compile(r"^>\s?", re.MULTILINE)
FENCE_RE = re.compile(r"```[a-zA-Z0-9_-]*\n?|```")


def strip_markdown(text: str) -> str:
    """Remove headings, emphasis, links, images, quotes, and code fences."""
    out = FENCE_RE.sub("", text)
    out = IMAGE_RE.sub(r"\1", out)
    out = LINK_RE.sub(r"\1", out)
    out = INLINE_CODE_RE.sub(r"\1", out)
    # Run twice to catch nested bold/italic markers
    out = EMPHASIS_RE.sub(r"\2", out)
    out = EMPHASIS_RE.sub(r"\2", out)
    out = HEADING_RE.sub("", out)
    out = BLOCKQUOTE_RE.sub("", out)
    return out.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Strip Markdown formatting to plain text")
    parser.add_argument("file", type=Path, help="Path to Markdown file")
    args = parser.parse_args()
    print(strip_markdown(args.file.read_text(encoding="utf-8")))


if __name__ == "__main__":
    main()
