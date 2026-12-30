"""Unit tests for the Python mini-projects in this repository."""

from __future__ import annotations

import importlib.util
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


calculator = load_module("calculator", "projects/01-calculator/calculator.py")
todo = load_module("todo", "projects/02-todo-cli/todo.py")
password_gen = load_module("password_gen", "projects/03-password-generator/password_gen.py")
guessing_game = load_module("guessing_game", "projects/04-number-guessing-game/game.py")
converter = load_module("converter", "projects/05-unit-converter/converter.py")
expenses = load_module("expenses", "projects/06-expense-tracker/expenses.py")
pomodoro = load_module("pomodoro", "projects/07-pomodoro-timer/pomodoro.py")
analyzer = load_module("analyzer", "projects/08-text-analyzer/analyzer.py")


class TestMiniProjects(unittest.TestCase):
    def test_calculator(self) -> None:
        self.assertEqual(calculator.calculate(7, "+", 5), 12)
        self.assertEqual(calculator.calculate(2, "**", 4), 16)
        with self.assertRaises(ZeroDivisionError):
            calculator.calculate(5, "/", 0)
        with self.assertRaises(ValueError):
            calculator.calculate(1, "^", 2)

    def test_todo_cli(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            task = todo.add_task("Buy milk", path)
            self.assertEqual(task["id"], 1)
            self.assertFalse(task["done"])
            done = todo.complete_task(1, path)
            self.assertTrue(done["done"])
            removed = todo.delete_task(1, path)
            self.assertEqual(removed["title"], "Buy milk")
            self.assertEqual(todo.load_tasks(path), [])

    def test_password_generator(self) -> None:
        pwd = password_gen.generate_password(16)
        self.assertEqual(len(pwd), 16)
        self.assertEqual(password_gen.rate_strength(pwd), "Strong")
        with self.assertRaises(ValueError):
            password_gen.generate_password(2)

    def test_number_guessing_game(self) -> None:
        self.assertEqual(guessing_game.evaluate_guess(10, 20), "low")
        self.assertEqual(guessing_game.evaluate_guess(30, 20), "high")
        self.assertEqual(guessing_game.evaluate_guess(20, 20), "correct")

    def test_unit_converter(self) -> None:
        self.assertAlmostEqual(converter.convert(1, "km", "m"), 1000.0)
        self.assertAlmostEqual(converter.convert(1, "kg", "g"), 1000.0)
        self.assertAlmostEqual(converter.convert(0, "c", "f"), 32.0)
        self.assertAlmostEqual(converter.convert(100, "c", "k"), 373.15)
        with self.assertRaises(ValueError):
            converter.convert(1, "km", "kg")

    def test_expense_tracker(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "expenses.json"
            expenses.add_expense(12.5, "food", "lunch", path, "2026-01-01")
            expenses.add_expense(7.5, "Food", "coffee", path, "2026-01-01")
            expenses.add_expense(30, "travel", "bus pass", path, "2026-01-02")
            summary = expenses.summarize_by_category(expenses.load_expenses(path))
            self.assertEqual(summary, {"food": 20.0, "travel": 30.0})

    def test_pomodoro_format(self) -> None:
        self.assertEqual(pomodoro.format_mmss(1500), "25:00")
        self.assertEqual(pomodoro.format_mmss(59), "00:59")
        self.assertEqual(pomodoro.format_mmss(-5), "00:00")

    def test_text_analyzer(self) -> None:
        stats = analyzer.analyze_text("Hello world! Hello Python. Python is fun.", top_n=2)
        self.assertEqual(stats["words"], 7)
        self.assertEqual(stats["unique_words"], 5)
        self.assertEqual(stats["sentences"], 3)
        self.assertEqual(stats["top_words"][0], ("hello", 2))


if __name__ == "__main__":
    unittest.main()
