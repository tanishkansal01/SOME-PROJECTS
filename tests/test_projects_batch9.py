"""Unit tests for mini-projects 91 through 107."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_module(name: str, relative_path: str):
    """Dynamically import a script from a hyphenated project folder."""
    spec = importlib.util.spec_from_file_location(name, ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


dfs = load_module("dfs", "projects/91-graph-dfs/dfs.py")
toposort = load_module("toposort", "projects/92-toposort/toposort.py")
dijkstra = load_module("dijkstra", "projects/93-dijkstra/dijkstra.py")
dsu = load_module("dsu", "projects/94-union-find/dsu.py")
trie = load_module("trie", "projects/95-trie-search/trie.py")
min_heap = load_module("min_heap", "projects/96-priority-queue/min_heap.py")
ring_buffer = load_module("ring_buffer", "projects/97-ring-buffer/ring_buffer.py")
bloom = load_module("bloom", "projects/98-bloom-filter/bloom.py")
bst = load_module("bst", "projects/99-bst/bst.py")
linked_list = load_module("linked_list", "projects/100-linked-list/linked_list.py")
moving_avg = load_module("moving_avg", "projects/101-moving-average/moving_avg.py")
percentile = load_module("percentile", "projects/102-percentiles/percentile.py")
vectors = load_module("vectors", "projects/103-vector-math/vectors.py")
pascal = load_module("pascal", "projects/104-pascal-triangle/pascal.py")
collatz = load_module("collatz", "projects/105-collatz/collatz.py")
armstrong = load_module("armstrong", "projects/106-armstrong/armstrong.py")
perfect = load_module("perfect", "projects/107-perfect-number/perfect.py")


class TestBatch9Projects(unittest.TestCase):
    def test_dfs_and_cycle(self) -> None:
        dag = {"A": ["B", "C"], "B": ["D"], "C": [], "D": []}
        self.assertEqual(dfs.dfs_order(dag, "A"), ["A", "B", "D", "C"])
        self.assertFalse(dfs.has_cycle_directed(dag))
        cyclic = {"A": ["B"], "B": ["A"]}
        self.assertTrue(dfs.has_cycle_directed(cyclic))

    def test_toposort(self) -> None:
        dag = {"A": ["C"], "B": ["C"], "C": ["D"], "D": []}
        order = toposort.topological_sort(dag)
        self.assertLess(order.index("A"), order.index("C"))
        self.assertLess(order.index("C"), order.index("D"))
        with self.assertRaises(ValueError):
            toposort.topological_sort({"A": ["B"], "B": ["A"]})

    def test_dijkstra(self) -> None:
        graph = {"A": [("B", 2), ("C", 5)], "B": [("C", 1)], "C": []}
        self.assertEqual(dijkstra.dijkstra(graph, "A"), {"A": 0.0, "B": 2.0, "C": 3.0})

    def test_union_find(self) -> None:
        ds = dsu.DisjointSet([1, 2, 3, 4])
        self.assertTrue(ds.union(1, 2))
        self.assertTrue(ds.union(2, 3))
        self.assertFalse(ds.union(1, 3))
        self.assertTrue(ds.connected(1, 3))
        self.assertFalse(ds.connected(1, 4))

    def test_trie(self) -> None:
        t = trie.Trie()
        for word in ("python", "pytest", "parse"):
            t.insert(word)
        self.assertTrue(t.contains("python"))
        self.assertEqual(t.autocomplete("py"), ["pytest", "python"])

    def test_min_heap(self) -> None:
        h = min_heap.MinHeap()
        for v in (5, 1, 4, 2, 3):
            h.push(v)
        self.assertEqual(h.peek(), 1)
        self.assertEqual([h.pop() for _ in range(len(h))], [1, 2, 3, 4, 5])

    def test_ring_buffer(self) -> None:
        rb: ring_buffer.RingBuffer[int] = ring_buffer.RingBuffer(3)
        for x in (1, 2, 3, 4):
            rb.push(x)
        self.assertEqual(rb.to_list(), [2, 3, 4])
        self.assertEqual(rb.pop(), 2)

    def test_bloom_filter(self) -> None:
        bf = bloom.BloomFilter(size=128, num_hashes=3)
        bf.add("alpha")
        self.assertTrue(bf.might_contain("alpha"))

    def test_bst(self) -> None:
        tree = bst.BinarySearchTree()
        for n in (5, 3, 7, 1, 4):
            tree.insert(n)
        self.assertEqual(tree.inorder(), [1, 3, 4, 5, 7])
        self.assertTrue(tree.contains(4))
        self.assertFalse(tree.contains(99))

    def test_linked_list(self) -> None:
        ll = linked_list.LinkedList()
        for v in (1, 2, 3):
            ll.append(v)
        ll.reverse()
        self.assertEqual(ll.to_list(), [3, 2, 1])

    def test_moving_average(self) -> None:
        self.assertEqual(moving_avg.moving_average([1, 2, 3, 4, 5], 3), [2.0, 3.0, 4.0])

    def test_percentile(self) -> None:
        self.assertEqual(percentile.percentile([10, 20, 30, 40, 50], 50), 30.0)
        self.assertEqual(percentile.percentile([0, 100], 25), 25.0)

    def test_vectors(self) -> None:
        self.assertEqual(vectors.dot_product([1, 2, 3], [4, 5, 6]), 32)
        self.assertEqual(vectors.cosine_similarity([1, 0], [0, 1]), 0.0)

    def test_pascal(self) -> None:
        self.assertEqual(pascal.pascal_triangle(4), [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]])

    def test_collatz(self) -> None:
        self.assertEqual(collatz.collatz_sequence(6), [6, 3, 10, 5, 16, 8, 4, 2, 1])

    def test_armstrong(self) -> None:
        self.assertTrue(armstrong.is_armstrong(153))
        self.assertFalse(armstrong.is_armstrong(123))

    def test_perfect(self) -> None:
        self.assertTrue(perfect.is_perfect(28))
        self.assertFalse(perfect.is_perfect(12))
        self.assertEqual(perfect.proper_divisors(12), [1, 2, 3, 4, 6])


if __name__ == "__main__":
    unittest.main()
