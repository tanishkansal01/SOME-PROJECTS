"""Base32 encoder and decoder CLI."""

from __future__ import annotations

import argparse
import base64
import binascii


def b32_encode(text: str) -> str:
    """Encode UTF-8 text into Base32."""
    return base64.b32encode(text.encode("utf-8")).decode("ascii")


def b32_decode(encoded: str) -> str:
    """Decode a Base32 string back into UTF-8 text."""
    try:
        raw = base64.b32decode(encoded.encode("ascii"), casefold=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("Invalid Base32 input.") from exc
    return raw.decode("utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Base32 encode/decode CLI")
    parser.add_argument("mode", choices=["encode", "decode"])
    parser.add_argument("text")
    args = parser.parse_args()

    try:
        print(b32_encode(args.text) if args.mode == "encode" else b32_decode(args.text))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
