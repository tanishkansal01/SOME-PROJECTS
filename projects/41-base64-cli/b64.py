"""Base64 encoder and decoder CLI."""

from __future__ import annotations

import argparse
import base64
import binascii


def encode_text(text: str) -> str:
    """Encode UTF-8 text into a Base64 string."""
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


def decode_text(encoded: str) -> str:
    """Decode a Base64 string back into UTF-8 text."""
    try:
        raw = base64.b64decode(encoded.encode("ascii"), validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("Invalid Base64 input.") from exc
    return raw.decode("utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Base64 encode/decode CLI")
    parser.add_argument("mode", choices=["encode", "decode"])
    parser.add_argument("text", help="Plain text or Base64 string")
    args = parser.parse_args()

    try:
        print(encode_text(args.text) if args.mode == "encode" else decode_text(args.text))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
