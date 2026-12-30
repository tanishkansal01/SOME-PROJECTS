"""Compute cryptographic checksums (SHA-256, SHA-1, MD5) for files or text."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

SUPPORTED_ALGORITHMS: tuple[str, ...] = ("sha256", "sha1", "md5")


def hash_bytes(data: bytes, algorithm: str = "sha256") -> str:
    """Return hexadecimal digest for raw bytes."""
    algo = algorithm.lower()
    if algo not in SUPPORTED_ALGORITHMS:
        raise ValueError(f"Unsupported algorithm '{algorithm}'. Choose from: {', '.join(SUPPORTED_ALGORITHMS)}")
    return hashlib.new(algo, data).hexdigest()


def hash_file(path: Path, algorithm: str = "sha256", chunk_size: int = 65536) -> str:
    """Stream a file in chunks and return its hexadecimal digest."""
    algo = algorithm.lower()
    if algo not in SUPPORTED_ALGORITHMS:
        raise ValueError(f"Unsupported algorithm '{algorithm}'.")
    digest = hashlib.new(algo)
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute file or text hashes")
    parser.add_argument("-a", "--algo", default="sha256", choices=SUPPORTED_ALGORITHMS)
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("-f", "--file", type=Path, help="Path to file")
    target.add_argument("-t", "--text", help="Inline text string")
    args = parser.parse_args()

    result = hash_file(args.file, args.algo) if args.file else hash_bytes(args.text.encode("utf-8"), args.algo)
    print(f"{args.algo.upper()}: {result}")


if __name__ == "__main__":
    main()
