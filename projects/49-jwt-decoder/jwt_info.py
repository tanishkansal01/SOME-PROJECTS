"""Decode and inspect JWT header and payload without verifying signature."""

from __future__ import annotations

import argparse
import base64
import json


def _b64url_decode(segment: str) -> bytes:
    padded = segment + "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(padded.encode("ascii"))


def decode_jwt(token: str) -> dict[str, object]:
    """Decode the header and payload segments of a 3-part JWT string."""
    parts = token.strip().split(".")
    if len(parts) != 3:
        raise ValueError("JWT must have 3 dot-separated segments.")
    header = json.loads(_b64url_decode(parts[0]).decode("utf-8"))
    payload = json.loads(_b64url_decode(parts[1]).decode("utf-8"))
    return {"header": header, "payload": payload}


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect JWT header and payload (no verification)")
    parser.add_argument("token", help="JWT string")
    args = parser.parse_args()

    try:
        decoded = decode_jwt(args.token)
    except (ValueError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Error: {exc}") from exc

    print("Header:")
    print(json.dumps(decoded["header"], indent=2))
    print("\nPayload:")
    print(json.dumps(decoded["payload"], indent=2))


if __name__ == "__main__":
    main()
