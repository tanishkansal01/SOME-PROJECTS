"""Unit tests for mini-projects 26 through 34."""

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


morse = load_module("morse", "projects/26-morse-code/morse.py")
url_info = load_module("url_info", "projects/27-url-parser/url_info.py")
strength = load_module("strength", "projects/28-password-checker/strength.py")
matrix = load_module("matrix", "projects/29-matrix-calculator/matrix.py")
strip_md = load_module("strip_md", "projects/30-markdown-stripper/strip_md.py")
subnet = load_module("subnet", "projects/31-ip-subnet-calc/subnet.py")
log_summary = load_module("log_summary", "projects/32-log-summarizer/log_summary.py")
flashcards = load_module("flashcards", "projects/33-flashcards/flashcards.py")
colors = load_module("colors", "projects/34-color-converter/colors.py")


class TestBatch4Projects(unittest.TestCase):
    def test_morse(self) -> None:
        encoded = morse.encode_morse("SOS 42")
        self.assertEqual(encoded, "... --- ... / ....- ..---")
        self.assertEqual(morse.decode_morse(encoded), "SOS 42")

    def test_url_parser(self) -> None:
        info = url_info.inspect_url("https://example.com:8443/api?a=1&b=2#top")
        self.assertEqual(info["scheme"], "https")
        self.assertEqual(info["host"], "example.com")
        self.assertEqual(info["port"], 8443)
        self.assertEqual(info["query"], {"a": ["1"], "b": ["2"]})
        self.assertEqual(info["fragment"], "top")

    def test_password_checker(self) -> None:
        self.assertEqual(strength.audit_password("password")["rating"], "Very Weak")
        self.assertEqual(strength.audit_password("S3cur3!Passw0rd")["rating"], "Strong")

    def test_matrix(self) -> None:
        a = [[1, 2], [3, 4]]
        b = [[5, 6], [7, 8]]
        self.assertEqual(matrix.add_matrices(a, b), [[6, 8], [10, 12]])
        self.assertEqual(matrix.multiply_matrices(a, b), [[19, 22], [43, 50]])
        self.assertEqual(matrix.transpose(a), [[1, 3], [2, 4]])

    def test_strip_markdown(self) -> None:
        raw = "# Hello\nThis is **bold** with a [link](https://example.com) and `code`."
        self.assertEqual(strip_md.strip_markdown(raw), "Hello\nThis is bold with a link and code.")

    def test_subnet_calc(self) -> None:
        info = subnet.subnet_info("192.168.1.10/24")
        self.assertEqual(info["network"], "192.168.1.0")
        self.assertEqual(info["broadcast"], "192.168.1.255")
        self.assertEqual(info["usable_hosts"], 254)

    def test_log_summarizer(self) -> None:
        sample = "INFO start\nWARN low disk\nERROR failed\nCRITICAL crash\n"
        summary = log_summary.summarize_logs(sample)
        self.assertEqual(summary["levels"], {"INFO": 1, "WARNING": 1, "ERROR": 1, "CRITICAL": 1})
        self.assertEqual(summary["error_count"], 2)

    def test_flashcards(self) -> None:
        self.assertTrue(flashcards.check_answer("OK", " ok "))
        self.assertGreaterEqual(len(flashcards.load_deck()), 5)

    def test_color_converter(self) -> None:
        self.assertEqual(colors.hex_to_rgb("#ff5733"), (255, 87, 51))
        self.assertEqual(colors.hex_to_rgb("#f0a"), (255, 0, 170))
        self.assertEqual(colors.rgb_to_hex(255, 87, 51), "#FF5733")
        self.assertEqual(colors.rgb_to_hsl(255, 0, 0), (0, 100, 50))


if __name__ == "__main__":
    unittest.main()
