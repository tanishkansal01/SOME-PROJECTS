"""Prefix Trie data structure with autocomplete lookup."""

from __future__ import annotations


class _TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_end: bool = False


class Trie:
    """Case-insensitive prefix tree for word search and autocomplete."""

    def __init__(self) -> None:
        self._root = _TrieNode()

    def insert(self, word: str) -> None:
        node = self._root
        for ch in word.lower():
            node = node.children.setdefault(ch, _TrieNode())
        node.is_end = True

    def contains(self, word: str) -> bool:
        node = self._find_node(word.lower())
        return node is not None and node.is_end

    def autocomplete(self, prefix: str) -> list[str]:
        low = prefix.lower()
        node = self._find_node(low)
        if node is None:
            return []
        results: list[str] = []

        def _collect(curr: _TrieNode, path: str) -> None:
            if curr.is_end:
                results.append(path)
            for ch in sorted(curr.children):
                _collect(curr.children[ch], path + ch)

        _collect(node, low)
        return results

    def _find_node(self, prefix: str) -> _TrieNode | None:
        node = self._root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node


if __name__ == "__main__":
    trie = Trie()
    for w in ("python", "pytest", "pyramid", "parse"):
        trie.insert(w)
    print("Autocomplete 'py':", trie.autocomplete("py"))
