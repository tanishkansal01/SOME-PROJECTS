"""Convert colors between HEX and RGB (and HSL)."""

from __future__ import annotations

import argparse
import colorsys
import re

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert a #RGB or #RRGGBB string to an (r, g, b) tuple."""
    match = HEX_RE.match(hex_color.strip())
    if not match:
        raise ValueError(f"Invalid HEX color '{hex_color}'.")
    raw = match.group(1)
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert (r, g, b) values in [0, 255] to uppercase #RRGGBB."""
    if not all(0 <= ch <= 255 for ch in (r, g, b)):
        raise ValueError("RGB values must be between 0 and 255.")
    return f"#{r:02X}{g:02X}{b:02X}"


def rgb_to_hsl(r: int, g: int, b: int) -> tuple[int, int, int]:
    """Convert (r, g, b) in [0, 255] to (h_deg, s_pct, l_pct)."""
    if not all(0 <= ch <= 255 for ch in (r, g, b)):
        raise ValueError("RGB values must be between 0 and 255.")
    h, l, s = colorsys.rgb_to_hls(r / 255.0, g / 255.0, b / 255.0)
    return round(h * 360), round(s * 100), round(l * 100)


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert HEX colors to RGB and HSL")
    parser.add_argument("color", help="HEX color (e.g. #ff5733 or #f0a)")
    args = parser.parse_args()

    try:
        r, g, b = hex_to_rgb(args.color)
        h, s, l = rgb_to_hsl(r, g, b)
        print(f"HEX : {rgb_to_hex(r, g, b)}")
        print(f"RGB : rgb({r}, {g}, {b})")
        print(f"HSL : hsl({h}, {s}%, {l}%)")
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
