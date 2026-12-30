"""Unit tests for mini-projects 09 through 17."""

from __future__ import annotations

import importlib.util
import random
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


ttt = load_module("tic_tac_toe", "projects/09-tic-tac-toe/tic_tac_toe.py")
countdown = load_module("countdown", "projects/10-countdown-timer/countdown.py")
dice = load_module("dice", "projects/11-dice-roller/dice.py")
quiz = load_module("quiz", "projects/12-quiz-cli/quiz.py")
cipher = load_module("cipher", "projects/13-caesar-cipher/cipher.py")
base_conv = load_module("base_conv", "projects/14-base-converter/base_conv.py")
hangman = load_module("hangman", "projects/15-hangman/hangman.py")
stopwatch = load_module("stopwatch", "projects/16-stopwatch/stopwatch.py")
toc = load_module("toc", "projects/17-markdown-toc/toc.py")


class TestMoreMiniProjects(unittest.TestCase):
    def test_tic_tac_toe(self) -> None:
        board = ttt.create_board()
        for pos in (1, 2, 3):
            ttt.make_move(board, pos, "X")
        self.assertEqual(ttt.check_winner(board), "X")
        with self.assertRaises(ValueError):
            ttt.make_move(board, 1, "O")

    def test_countdown_timer(self) -> None:
        self.assertEqual(countdown.parse_duration("90"), 90)
        self.assertEqual(countdown.parse_duration("05:30"), 330)
        self.assertEqual(countdown.parse_duration("01:02:03"), 3723)
        self.assertEqual(countdown.format_hms(3723), "01:02:03")

    def test_dice_roller(self) -> None:
        self.assertEqual(dice.parse_notation("2d6+3"), (2, 6, 3))
        self.assertEqual(dice.parse_notation("d20"), (1, 20, 0))
        res = dice.roll_dice("2d6+1", rng=random.Random(42))
        self.assertEqual(len(res["rolls"]), 2)
        self.assertEqual(res["total"], sum(res["rolls"]) + 1)

    def test_quiz_scoring(self) -> None:
        answers = [2, 4, 1, 1, 3]
        self.assertEqual(quiz.score_quiz(quiz.QUESTIONS, answers), (4, 5))

    def test_caesar_cipher(self) -> None:
        encrypted = cipher.encrypt("Hello, World!", 3)
        self.assertEqual(encrypted, "Khoor, Zruog!")
        self.assertEqual(cipher.decrypt(encrypted, 3), "Hello, World!")

    def test_base_converter(self) -> None:
        self.assertEqual(base_conv.convert_base("255", 10, 16), "FF")
        self.assertEqual(base_conv.convert_base("1010", 2, 10), "10")
        self.assertEqual(base_conv.convert_base("-15", 10, 2), "-1111")

    def test_hangman(self) -> None:
        self.assertEqual(hangman.mask_word("python", {"p", "o"}), "p _ _ _ o _")
        self.assertFalse(hangman.is_won("cat", {"c", "a"}))
        self.assertTrue(hangman.is_won("cat", {"c", "a", "t"}))

    def test_stopwatch_format(self) -> None:
        self.assertEqual(stopwatch.format_elapsed(65.34), "01:05.34")
        self.assertEqual(stopwatch.format_elapsed(-1), "00:00.00")

    def test_markdown_toc(self) -> None:
        sample = "# Title\n## Setup Guide\n### Install\n```md\n## Ignored\n```\n## Usage"
        expected = "- [Setup Guide](#setup-guide)\n  - [Install](#install)\n- [Usage](#usage)"
        self.assertEqual(toc.generate_toc(sample), expected)


if __name__ == "__main__":
    unittest.main()
