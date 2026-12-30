# SOME-PROJECTS

A collection of small, dependency-free Python 3 CLI mini-projects.

## Projects

| # | Project | Path | Run Command |
|---|---------|------|-------------|
| 01 | CLI Calculator | `projects/01-calculator/calculator.py` | `python3 projects/01-calculator/calculator.py` |
| 02 | To-Do List Manager | `projects/02-todo-cli/todo.py` | `python3 projects/02-todo-cli/todo.py add "Learn Python"` |
| 03 | Password Generator | `projects/03-password-generator/password_gen.py` | `python3 projects/03-password-generator/password_gen.py -l 16` |
| 04 | Number Guessing Game | `projects/04-number-guessing-game/game.py` | `python3 projects/04-number-guessing-game/game.py` |
| 05 | Unit Converter | `projects/05-unit-converter/converter.py` | `python3 projects/05-unit-converter/converter.py 10 km mi` |
| 06 | Expense Tracker | `projects/06-expense-tracker/expenses.py` | `python3 projects/06-expense-tracker/expenses.py summary` |
| 07 | Pomodoro Timer | `projects/07-pomodoro-timer/pomodoro.py` | `python3 projects/07-pomodoro-timer/pomodoro.py -w 25 -b 5` |
| 08 | Text Analyzer | `projects/08-text-analyzer/analyzer.py` | `python3 projects/08-text-analyzer/analyzer.py -t "Hello world!"` |

## Requirements

- Python 3.10+ (standard library only, no third-party packages required)

## Running Tests

```bash
python3 -m unittest discover -s tests -v
```