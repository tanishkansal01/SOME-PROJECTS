"""Count XML element tags in a document."""

from __future__ import annotations

import argparse
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path


def count_xml_tags(xml_text: str) -> dict[str, int]:
    """Parse XML text and return counts of each element tag."""
    root = ET.fromstring(xml_text)
    counts = Counter(elem.tag for elem in root.iter())
    return dict(sorted(counts.items()))


def main() -> None:
    parser = argparse.ArgumentParser(description="Count element tags in an XML file")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()

    try:
        counts = count_xml_tags(args.file.read_text(encoding="utf-8"))
    except ET.ParseError as exc:
        raise SystemExit(f"XML parse error: {exc}") from exc

    for tag, count in counts.items():
        print(f"{tag:<20} {count}")


if __name__ == "__main__":
    main()
