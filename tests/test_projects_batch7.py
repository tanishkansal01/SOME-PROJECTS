"""Unit tests for mini-projects 58 through 71."""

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


email_check = load_module("email_check", "projects/58-email-validator/email_check.py")
isbn = load_module("isbn", "projects/59-isbn-validator/isbn.py")
luhn = load_module("luhn", "projects/60-luhn-checker/luhn.py")
rle = load_module("rle", "projects/61-rle-encoder/rle.py")
rot13 = load_module("rot13", "projects/62-rot13/rot13.py")
vigenere = load_module("vigenere", "projects/63-vigenere-cipher/vigenere.py")
hamming = load_module("hamming", "projects/64-hamming-distance/hamming.py")
edit_dist = load_module("edit_dist", "projects/65-edit-distance/edit_dist.py")
bsearch = load_module("bsearch", "projects/66-binary-search/bsearch.py")
sort_cmp = load_module("sort_cmp", "projects/67-sort-compare/sort_cmp.py")
csv2md = load_module("csv2md", "projects/68-csv-to-md/csv2md.py")
json_flat = load_module("json_flat", "projects/69-json-flatten/json_flat.py")
semver = load_module("semver", "projects/70-semver-tool/semver.py")
http_info = load_module("http_info", "projects/71-http-status/http_info.py")


class TestBatch7Projects(unittest.TestCase):
    def test_email_validator(self) -> None:
        self.assertTrue(email_check.is_valid_email("user@example.com"))
        self.assertFalse(email_check.is_valid_email("bad..user@example.com"))
        self.assertFalse(email_check.is_valid_email("not-an-email"))

    def test_isbn_validator(self) -> None:
        self.assertTrue(isbn.is_valid_isbn10("0-306-40615-2"))
        self.assertTrue(isbn.is_valid_isbn13("978-0-306-40615-7"))
        self.assertFalse(isbn.is_valid_isbn("978-0-306-40615-0"))

    def test_luhn_checker(self) -> None:
        self.assertTrue(luhn.luhn_valid("79927398713"))
        self.assertFalse(luhn.luhn_valid("79927398714"))

    def test_rle(self) -> None:
        encoded = rle.rle_encode("AAABBBCC")
        self.assertEqual(encoded, "3A3B2C")
        self.assertEqual(rle.rle_decode(encoded), "AAABBBCC")

    def test_rot13(self) -> None:
        self.assertEqual(rot13.rot13("Hello"), "Uryyb")
        self.assertEqual(rot13.rot13("Uryyb"), "Hello")

    def test_vigenere(self) -> None:
        enc = vigenere.encrypt("ATTACKATDAWN", "LEMON")
        self.assertEqual(enc, "LXFOPVEFRNHR")
        self.assertEqual(vigenere.decrypt(enc, "LEMON"), "ATTACKATDAWN")

    def test_hamming_distance(self) -> None:
        self.assertEqual(hamming.hamming_distance("karolin", "kathrin"), 3)
        with self.assertRaises(ValueError):
            hamming.hamming_distance("abc", "ab")

    def test_edit_distance(self) -> None:
        self.assertEqual(edit_dist.edit_distance("kitten", "sitting"), 3)
        self.assertEqual(edit_dist.edit_distance("same", "same"), 0)

    def test_binary_search(self) -> None:
        idx, steps = bsearch.binary_search([1, 3, 5, 7, 9, 11], 7)
        self.assertEqual(idx, 3)
        self.assertTrue(len(steps) >= 1)
        self.assertEqual(bsearch.binary_search([1, 3, 5], 4)[0], -1)

    def test_sort_compare(self) -> None:
        data = [4, 2, 3, 1]
        self.assertEqual(sort_cmp.bubble_sort_count(data)[0], [1, 2, 3, 4])
        self.assertEqual(sort_cmp.insertion_sort_count(data)[0], [1, 2, 3, 4])

    def test_csv_to_markdown(self) -> None:
        md = csv2md.csv_to_markdown("name,score\nAlice,95\n")
        self.assertEqual(md, "| name | score |\n| --- | --- |\n| Alice | 95 |")

    def test_json_flatten(self) -> None:
        flat = json_flat.flatten_json({"a": {"b": [1, 2]}, "c": 3})
        self.assertEqual(flat, {"a.b.0": 1, "a.b.1": 2, "c": 3})

    def test_semver(self) -> None:
        self.assertEqual(semver.compare_semver("v1.2.3", "1.2.3"), 0)
        self.assertEqual(semver.compare_semver("1.9.0", "1.10.0"), -1)
        self.assertEqual(semver.compare_semver("2.0.0", "1.9.9"), 1)

    def test_http_status(self) -> None:
        info = http_info.describe_status(404)
        self.assertEqual(info["phrase"], "Not Found")


if __name__ == "__main__":
    unittest.main()
