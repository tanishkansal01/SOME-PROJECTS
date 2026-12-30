"""Unit tests for mini-projects 18 through 25."""

from __future__ import annotations

import importlib.util
import json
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


rps = load_module("rps", "projects/18-rock-paper-scissors/rps.py")
bmi = load_module("bmi", "projects/19-bmi-calculator/bmi.py")
palindrome = load_module("palindrome", "projects/20-palindrome-checker/palindrome.py")
anagram = load_module("anagram", "projects/21-anagram-checker/anagram.py")
primes = load_module("primes", "projects/22-prime-tools/primes.py")
roman = load_module("roman", "projects/23-roman-numerals/roman.py")
json_fmt = load_module("json_fmt", "projects/24-json-formatter/json_fmt.py")
csv2json = load_module("csv2json", "projects/25-csv-to-json/csv2json.py")


class TestBatch3Projects(unittest.TestCase):
    def test_rps(self) -> None:
        self.assertEqual(rps.decide_winner("rock", "scissors"), "player")
        self.assertEqual(rps.decide_winner("paper", "scissors"), "computer")
        self.assertEqual(rps.decide_winner("rock", "rock"), "draw")

    def test_bmi(self) -> None:
        self.assertEqual(bmi.calculate_bmi(70, 1.75), 22.86)
        self.assertEqual(bmi.classify_bmi(17.0), "Underweight")
        self.assertEqual(bmi.classify_bmi(22.86), "Normal weight")
        self.assertEqual(bmi.classify_bmi(27.0), "Overweight")

    def test_palindrome(self) -> None:
        self.assertTrue(palindrome.is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(palindrome.is_palindrome("python"))

    def test_anagram(self) -> None:
        self.assertTrue(anagram.are_anagrams("listen", "silent"))
        self.assertFalse(anagram.are_anagrams("hello", "world"))
        self.assertEqual(anagram.group_anagrams(["eat", "tea", "bat"]), [["eat", "tea"], ["bat"]])

    def test_primes(self) -> None:
        self.assertTrue(primes.is_prime(29))
        self.assertFalse(primes.is_prime(1))
        self.assertEqual(primes.primes_up_to(20), [2, 3, 5, 7, 11, 13, 17, 19])

    def test_roman(self) -> None:
        self.assertEqual(roman.int_to_roman(1994), "MCMXCIV")
        self.assertEqual(roman.roman_to_int("MCMXCIV"), 1994)
        with self.assertRaises(ValueError):
            roman.roman_to_int("IIII")

    def test_json_formatter(self) -> None:
        self.assertEqual(json_fmt.format_json('{"b": 1, "a": 2}', indent=None, sort_keys=True), '{"a":2,"b":1}')

    def test_csv_to_json(self) -> None:
        output = csv2json.csv_to_json("name,age\nAlice,25\nBob,30\n")
        self.assertEqual(json.loads(output), [{"name": "Alice", "age": "25"}, {"name": "Bob", "age": "30"}])


if __name__ == "__main__":
    unittest.main()
