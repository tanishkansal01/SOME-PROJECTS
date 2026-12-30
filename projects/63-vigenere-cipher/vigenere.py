"""Vigenere cipher encrypt/decrypt CLI."""

from __future__ import annotations

import argparse


def _transform(text: str, key: str, sign: int) -> str:
    clean_key = [ord(ch.lower()) - ord("a") for ch in key if ch.isalpha()]
    if not clean_key:
        raise ValueError("Key must contain at least one alphabetic letter.")
    out: list[str] = []
    key_idx = 0
    for ch in text:
        if "a" <= ch <= "z":
            shift = sign * clean_key[key_idx % len(clean_key)]
            out.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
            key_idx += 1
        elif "A" <= ch <= "Z":
            shift = sign * clean_key[key_idx % len(clean_key)]
            out.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
            key_idx += 1
        else:
            out.append(ch)
    return "".join(out)


def encrypt(text: str, key: str) -> str:
    return _transform(text, key, 1)


def decrypt(text: str, key: str) -> str:
    return _transform(text, key, -1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Vigenere cipher CLI")
    parser.add_argument("mode", choices=["encrypt", "decrypt"])
    parser.add_argument("key", help="Alphabetic keyword")
    parser.add_argument("text", help="Input text")
    args = parser.parse_args()

    try:
        print(encrypt(args.text, args.key) if args.mode == "encrypt" else decrypt(args.text, args.key))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
