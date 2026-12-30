"""Unit tests for mini-projects 44 through 57."""

from __future__ import annotations

import base64
import importlib.util
import json
import random
import tempfile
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


gcd_lcm = load_module("gcd_lcm", "projects/44-gcd-lcm/gcd_lcm.py")
temp_stats = load_module("temp_stats", "projects/45-temp-analyzer/temp_stats.py")
tip = load_module("tip", "projects/46-tip-splitter/tip.py")
morse_quiz = load_module("morse_quiz", "projects/47-morse-quiz/morse_quiz.py")
cron_info = load_module("cron_info", "projects/48-cron-explainer/cron_info.py")
jwt_info = load_module("jwt_info", "projects/49-jwt-decoder/jwt_info.py")
regex_test = load_module("regex_test", "projects/50-regex-tester/regex_test.py")
ip_check = load_module("ip_check", "projects/51-ip-checker/ip_check.py")
env_check = load_module("env_check", "projects/52-env-validator/env_check.py")
tree = load_module("tree", "projects/53-tree-cli/tree.py")
wrap = load_module("wrap", "projects/54-text-wrapper/wrap.py")
date_diff = load_module("date_diff", "projects/55-date-diff/date_diff.py")
letter_freq = load_module("letter_freq", "projects/56-letter-freq/letter_freq.py")
csv_stats = load_module("csv_stats", "projects/57-csv-stats/csv_stats.py")


class TestBatch6Projects(unittest.TestCase):
    def test_gcd_lcm(self) -> None:
        self.assertEqual(gcd_lcm.compute_gcd([12, 18, 24]), 6)
        self.assertEqual(gcd_lcm.compute_lcm([4, 6, 8]), 24)

    def test_temp_analyzer(self) -> None:
        csv_data = "day,temp\nMon,20\nTue,25\nWed,30\n"
        stats = temp_stats.analyze_temperatures(csv_data)
        self.assertEqual(stats["min"], 20.0)
        self.assertEqual(stats["max"], 30.0)
        self.assertEqual(stats["mean"], 25.0)

    def test_tip_splitter(self) -> None:
        res = tip.split_bill(100, tip_percent=20, people=4)
        self.assertEqual(res["total"], 120.0)
        self.assertEqual(res["per_person"], 30.0)

    def test_morse_quiz(self) -> None:
        qs = morse_quiz.generate_questions(3, rng=random.Random(1))
        self.assertEqual(len(qs), 3)
        self.assertTrue(morse_quiz.check_letter("A", " a "))

    def test_cron_explainer(self) -> None:
        info = cron_info.explain_cron("*/15 9 * * 1")
        self.assertEqual(info["minute"], "every 15 minute(s)")
        self.assertEqual(info["month"], "every month")

    def test_jwt_decoder(self) -> None:
        hdr = base64.urlsafe_b64encode(json.dumps({"alg": "HS256"}).encode()).rstrip(b"=").decode()
        pld = base64.urlsafe_b64encode(json.dumps({"sub": "u1"}).encode()).rstrip(b"=").decode()
        decoded = jwt_info.decode_jwt(f"{hdr}.{pld}.sig")
        self.assertEqual(decoded["header"], {"alg": "HS256"})
        self.assertEqual(decoded["payload"], {"sub": "u1"})

    def test_regex_tester(self) -> None:
        matches = regex_test.find_matches(r"\d+", "a12b34")
        self.assertEqual([m["match"] for m in matches], ["12", "34"])

    def test_ip_checker(self) -> None:
        self.assertTrue(ip_check.ip_in_cidr("192.168.1.42", "192.168.1.0/24"))
        self.assertFalse(ip_check.ip_in_cidr("10.0.0.1", "192.168.1.0/24"))

    def test_env_validator(self) -> None:
        sample = '# comment\nAPI_KEY="abc"\n123BAD=nope\nBROKEN_LINE\n'
        variables, errors = env_check.parse_env(sample)
        self.assertEqual(variables, {"API_KEY": "abc"})
        self.assertEqual(len(errors), 2)

    def test_tree_cli(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sub").mkdir()
            (root / "sub" / "a.txt").write_text("hi", encoding="utf-8")
            output = tree.build_tree(root, max_depth=2)
            self.assertIn("sub", output)
            self.assertIn("a.txt", output)

    def test_text_wrapper(self) -> None:
        wrapped = wrap.wrap_text("one two three four five six", width=12)
        self.assertTrue(all(len(line) <= 12 for line in wrapped.splitlines()))

    def test_date_diff(self) -> None:
        diff = date_diff.date_diff("2026-01-01", "2026-01-11")
        self.assertEqual(diff["days"], 10)
        self.assertEqual(diff["weeks"], 1)
        self.assertEqual(diff["remaining_days"], 3)

    def test_letter_freq(self) -> None:
        freqs = letter_freq.letter_frequencies("aab")
        self.assertEqual(freqs["a"], 66.67)
        self.assertEqual(freqs["b"], 33.33)

    def test_csv_stats(self) -> None:
        res = csv_stats.summarize_column("name,score\nA,10\nB,20\nC,30\n", "score")
        self.assertEqual(res["sum"], 60.0)
        self.assertEqual(res["mean"], 20.0)


if __name__ == "__main__":
    unittest.main()
