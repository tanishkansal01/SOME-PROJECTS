"""Caesar cipher encoder and decoder CLI."""

from __future__ import annotations

import argparse


def shift_text(text: str, shift: int) -> str:
    """Shift ASCII letters by `shift` positions while preserving case and punctuation."""
    offset = shift % 26
    result: list[str] = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + offset) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + offset) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)


def encrypt(text: str, shift: int) -> str:
    return shift_text(text, shift)


def decrypt(text: str, shift: int) -> str:
    return shift_text(text, -shift)


def main() -> None:
    parser = argparse.ArgumentParser(description="Caesar Cipher CLI")
    parser.add_argument("mode", choices=["encrypt", "decrypt"], help="Operation mode")
    parser.add_argument("shift", type=int, help="Shift value (integer)")
    parser.add_argument("text", help="Input text")
    args = parser.parse_args()

    output = encrypt(args.text, args.shift) if args.mode == "encrypt" else decrypt(args.text, args.shift)
    print(output)


if __name__ == "__main__":
    main()
