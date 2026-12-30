"""Simple probabilistic Bloom filter using standard library hashes."""

from __future__ import annotations

import hashlib


class BloomFilter:
    """Compact bit-array Bloom filter for approximate set membership."""

    def __init__(self, size: int = 128, num_hashes: int = 3) -> None:
        if size < 8 or num_hashes < 1:
            raise ValueError("Require size >= 8 and num_hashes >= 1.")
        self.size = size
        self.num_hashes = num_hashes
        self._bits = bytearray(size)

    def _indices(self, item: str) -> list[int]:
        raw = item.encode("utf-8")
        indices: list[int] = []
        for seed in range(self.num_hashes):
            digest = hashlib.blake2b(raw, digest_size=8, person=str(seed).encode("ascii")).digest()
            indices.append(int.from_bytes(digest, "big") % self.size)
        return indices

    def add(self, item: str) -> None:
        for idx in self._indices(item):
            self._bits[idx] = 1

    def might_contain(self, item: str) -> bool:
        return all(self._bits[idx] == 1 for idx in self._indices(item))


if __name__ == "__main__":
    bf = BloomFilter(size=64, num_hashes=3)
    bf.add("python")
    bf.add("github")
    print("python:", bf.might_contain("python"))
    print("rust  :", bf.might_contain("rust"))
