"""Unit tests for mini-projects 35 through 43."""

from __future__ import annotations

import importlib.util
import random
import tempfile
import unittest
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_module(name: str, relative_path: str):
    """Dynamically import a script from a hyphenated project folder."""
    spec = importlib.util.spec_from_file_location(name, ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


fib = load_module("fib", "projects/35-fibonacci/fib.py")
stats_cli = load_module("stats_cli", "projects/36-stats-cli/stats_cli.py")
hasher = load_module("hasher", "projects/37-file-hasher/hasher.py")
slugify = load_module("slugify", "projects/38-slug-generator/slugify.py")
scramble = load_module("scramble", "projects/39-word-scramble/scramble.py")
cal_tool = load_module("cal_tool", "projects/40-calendar-tool/cal_tool.py")
b64 = load_module("b64", "projects/41-base64-cli/b64.py")
diff_tool = load_module("diff_tool", "projects/42-diff-checker/diff_tool.py")
uuid_gen = load_module("uuid_gen", "projects/43-uuid-generator/uuid_gen.py")


class TestBatch5Projects(unittest.TestCase):
    def test_fibonacci(self) -> None:
        self.assertEqual(fib.fibonacci_sequence(7), [0, 1, 1, 2, 3, 5, 8])
        self.assertEqual(fib.fibonacci_nth(10), 55)

    def test_stats_cli(self) -> None:
        res = stats_cli.compute_stats([10, 20, 30, 40])
        self.assertEqual(res["mean"], 25.0)
        self.assertEqual(res["median"], 25.0)
        self.assertEqual(res["min"], 10)
        self.assertEqual(res["max"], 40)

    def test_file_hasher(self) -> None:
        expected = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
        self.assertEqual(hasher.hash_bytes(b"hello", "sha256"), expected)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "hello.txt"
            p.write_bytes(b"hello")
            self.assertEqual(hasher.hash_file(p, "sha256"), expected)

    def test_slugify(self) -> None:
        self.assertEqual(slugify.make_slug("Hello, Café World! 2026"), "hello-cafe-world-2026")
        self.assertEqual(slugify.make_slug("Python & CLI", "_"), "python_cli")

    def test_word_scramble(self) -> None:
        word = "terminal"
        shuffled = scramble.scramble_word(word, rng=random.Random(7))
        self.assertEqual(sorted(shuffled), sorted(word))
        self.assertNotEqual(shuffled, word)

    def test_calendar_tool(self) -> None:
        self.assertTrue(cal_tool.is_leap_year(2024))
        self.assertFalse(cal_tool.is_leap_year(2025))
        self.assertIn("January 2026", cal_tool.render_month(2026, 1))

    def test_base64_cli(self) -> None:
        encoded = b64.encode_text("hello world")
        self.assertEqual(encoded, "aGVsbG8gd29ybGQ=")
        self.assertEqual(b64.decode_text(encoded), "hello world")

    def test_diff_checker(self) -> None:
        diff = diff_tool.unified_diff_text("a\nb\n", "a\nc\n")
        self.assertIn("-b", diff)
        self.assertIn("+c", diff)

    def test_uuid_generator(self) -> None:
        values = uuid_gen.generate_uuids(3, uppercase=True)
        self.assertEqual(len(values), 3)
        for val in values:
            self.assertEqual(val, val.upper())
            self.assertEqual(uuid.UUID(val).version, 4)


if __name__ == "__main__":
    unittest.main()
