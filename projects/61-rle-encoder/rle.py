"""Run-Length Encoding (RLE) compressor and decompressor CLI."""

from __future__ import annotations

import argparse
import re

TOKEN_RE = re.compile(r"(\d+)(.)")


def rle_encode(text: str) -> str:
    """Encode consecutive repeated characters as <count><char> pairs."""
    if not text:
        return ""
    out: list[str] = []
    prev = text[0]
    count = 1
    for ch in text[1:]:
        if ch == prev:
            count += 1
        else:
            out.append(f"{count}{prev}")
            prev = ch
            count = 1
    out.append(f"{count}{prev}")
    return "".join(out)


def rle_decode(encoded: str) -> str:
    """Decode a string previously compressed with `rle_encode`."""
    if not encoded:
        return ""
    parts = TOKEN_RE.findall(encoded)
    if "".join(f"{n}{ch}" for n, ch in parts) != encoded:
        raise ValueError("Invalid RLE-encoded string.")
    return "".join(ch * int(n) for n, ch in parts)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run-Length Encoding CLI")
    parser.add_argument("mode", choices=["encode", "decode"])
    parser.add_argument("text")
    args = parser.parse_args()

    try:
        print(rle_encode(args.text) if args.mode == "encode" else rle_decode(args.text))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
