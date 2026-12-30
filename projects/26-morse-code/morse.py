"""Morse code encoder and decoder CLI."""

from __future__ import annotations

import argparse

TEXT_TO_MORSE: dict[str, str] = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
}
MORSE_TO_TEXT: dict[str, str] = {code: char for char, code in TEXT_TO_MORSE.items()}


def encode_morse(text: str) -> str:
    """Encode alphanumeric text to Morse code (words separated by ' / ')."""
    words: list[str] = []
    for word in text.upper().split():
        symbols = [TEXT_TO_MORSE[ch] for ch in word if ch in TEXT_TO_MORSE]
        if symbols:
            words.append(" ".join(symbols))
    return " / ".join(words)


def decode_morse(code: str) -> str:
    """Decode Morse code (letters by space, words by '/') back to text."""
    words: list[str] = []
    for morse_word in code.strip().split("/"):
        letters = []
        for token in morse_word.strip().split():
            if token not in MORSE_TO_TEXT:
                raise ValueError(f"Unknown Morse symbol: '{token}'")
            letters.append(MORSE_TO_TEXT[token])
        if letters:
            words.append("".join(letters))
    return " ".join(words)


def main() -> None:
    parser = argparse.ArgumentParser(description="Encode or decode Morse code")
    parser.add_argument("mode", choices=["encode", "decode"])
    parser.add_argument("text", help="Plain text or Morse code string")
    args = parser.parse_args()

    try:
        print(encode_morse(args.text) if args.mode == "encode" else decode_morse(args.text))
    except ValueError as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
