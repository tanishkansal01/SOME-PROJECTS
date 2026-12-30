"""Print an ASCII directory tree."""

from __future__ import annotations

import argparse
from pathlib import Path


def build_tree(root: Path, max_depth: int = 3, include_hidden: bool = False) -> str:
    """Return an ASCII tree string starting from `root`."""
    lines = [root.name or str(root)]

    def _walk(directory: Path, prefix: str, depth: int) -> None:
        if depth >= max_depth:
            return
        entries = sorted(
            (e for e in directory.iterdir() if include_hidden or not e.name.startswith(".")),
            key=lambda p: (p.is_file(), p.name.lower()),
        )
        for idx, entry in enumerate(entries):
            is_last = idx == len(entries) - 1
            connector = "└── " if is_last else "├── "
            lines.append(f"{prefix}{connector}{entry.name}")
            if entry.is_dir():
                extension = "    " if is_last else "│   "
                _walk(entry, prefix + extension, depth + 1)

    _walk(root, "", 0)
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Print directory tree")
    parser.add_argument("path", type=Path, nargs="?", default=Path("."))
    parser.add_argument("-d", "--depth", type=int, default=3, help="Maximum traversal depth")
    parser.add_argument("-a", "--all", action="store_true", help="Include hidden files")
    args = parser.parse_args()

    print(build_tree(args.path, max_depth=max(1, args.depth), include_hidden=args.all))


if __name__ == "__main__":
    main()
