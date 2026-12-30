"""Unit tests for mini-projects 72 through 90."""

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


comb = load_module("comb", "projects/72-combinatorics/comb.py")
quadratic = load_module("quadratic", "projects/73-quadratic-solver/quadratic.py")
interest = load_module("interest", "projects/74-compound-interest/interest.py")
emi = load_module("emi", "projects/75-loan-emi/emi.py")
savings = load_module("savings", "projects/76-savings-goal/savings.py")
b32 = load_module("b32", "projects/77-base32-cli/b32.py")
url_codec = load_module("url_codec", "projects/78-url-codec/url_codec.py")
html_esc = load_module("html_esc", "projects/79-html-escape/html_esc.py")
ini2json = load_module("ini2json", "projects/80-ini-to-json/ini2json.py")
xml_info = load_module("xml_info", "projects/81-xml-inspector/xml_info.py")
loc = load_module("loc", "projects/82-loc-counter/loc.py")
dups = load_module("dups", "projects/83-duplicate-lines/dups.py")
ranker = load_module("ranker", "projects/84-word-ranker/ranker.py")
pangram = load_module("pangram", "projects/85-pangram-checker/pangram.py")
isogram = load_module("isogram", "projects/86-isogram-checker/isogram.py")
brackets = load_module("brackets", "projects/87-bracket-validator/brackets.py")
rpn = load_module("rpn", "projects/88-rpn-calculator/rpn.py")
lru = load_module("lru", "projects/89-lru-cache/lru.py")
bfs = load_module("bfs", "projects/90-graph-bfs/bfs.py")


class TestBatch8Projects(unittest.TestCase):
    def test_combinatorics(self) -> None:
        self.assertEqual(comb.factorial(5), 120)
        self.assertEqual(comb.permutations(5, 2), 20)
        self.assertEqual(comb.combinations(5, 2), 10)

    def test_quadratic(self) -> None:
        r1, r2 = quadratic.solve_quadratic(1, -3, 2)
        self.assertEqual(sorted([r1, r2]), [1.0, 2.0])
        c1, c2 = quadratic.solve_quadratic(1, 0, 1)
        self.assertIsInstance(c1, complex)
        self.assertIsInstance(c2, complex)

    def test_compound_interest(self) -> None:
        res = interest.compound_interest(1000, 10, 1, compounds_per_year=1)
        self.assertEqual(res["amount"], 1100.0)
        self.assertEqual(res["interest"], 100.0)

    def test_loan_emi(self) -> None:
        res = emi.calculate_emi(1200, 0, 12)
        self.assertEqual(res["emi"], 100.0)
        self.assertEqual(res["total_interest"], 0.0)

    def test_savings_goal(self) -> None:
        self.assertEqual(savings.months_to_goal(1000, 300, current=200), 3)
        self.assertEqual(savings.months_to_goal(500, 100, current=500), 0)

    def test_base32(self) -> None:
        enc = b32.b32_encode("hello")
        self.assertEqual(b32.b32_decode(enc), "hello")

    def test_url_codec(self) -> None:
        enc = url_codec.url_encode("a b&c=1")
        self.assertEqual(enc, "a%20b%26c%3D1")
        self.assertEqual(url_codec.url_decode(enc), "a b&c=1")

    def test_html_escape(self) -> None:
        esc = html_esc.escape_html('<a href="x">hi</a>')
        self.assertEqual(html_esc.unescape_html(esc), '<a href="x">hi</a>')

    def test_ini_to_json(self) -> None:
        data = ini2json.ini_to_dict("[app]\nHost = localhost\nPort = 8080\n")
        self.assertEqual(data, {"app": {"Host": "localhost", "Port": "8080"}})

    def test_xml_inspector(self) -> None:
        counts = xml_info.count_xml_tags("<root><item/><item/></root>")
        self.assertEqual(counts, {"item": 2, "root": 1})

    def test_loc_counter(self) -> None:
        stats = loc.count_lines("# comment\n\nx = 1\ny = 2\n")
        self.assertEqual(stats, {"total": 4, "code": 2, "comment": 1, "blank": 1})

    def test_duplicate_lines(self) -> None:
        dups_map = dups.find_duplicates("a\nb\na\nc\na\nb\n")
        self.assertEqual(dups_map, {"a": 3, "b": 2})

    def test_word_ranker(self) -> None:
        top = ranker.rank_words("the Python code and python tests in the python repo", top_n=1)
        self.assertEqual(top, [("python", 3)])

    def test_pangram(self) -> None:
        self.assertTrue(pangram.is_pangram("The quick brown fox jumps over the lazy dog"))
        self.assertFalse(pangram.is_pangram("Hello world"))

    def test_isogram(self) -> None:
        self.assertTrue(isogram.is_isogram("lumberjacks"))
        self.assertFalse(isogram.is_isogram("letter"))

    def test_brackets(self) -> None:
        self.assertTrue(brackets.is_balanced("([{}])"))
        self.assertFalse(brackets.is_balanced("([)]"))

    def test_rpn(self) -> None:
        self.assertEqual(rpn.eval_rpn("3 4 + 2 *"), 14.0)
        with self.assertRaises(ZeroDivisionError):
            rpn.eval_rpn("4 0 /")

    def test_lru_cache(self) -> None:
        cache: lru.LRUCache[str, int] = lru.LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        cache.put("c", 3)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.keys(), ["a", "c"])

    def test_graph_bfs(self) -> None:
        graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": ["E"]}
        self.assertEqual(bfs.shortest_path(graph, "A", "E"), ["A", "B", "D", "E"])
        self.assertIsNone(bfs.shortest_path(graph, "A", "Z"))


if __name__ == "__main__":
    unittest.main()
