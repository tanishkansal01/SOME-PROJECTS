"""CLI to-do list manager with JSON file persistence."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DEFAULT_FILE = Path("tasks.json")


def load_tasks(path: Path = DEFAULT_FILE) -> list[dict[str, Any]]:
    """Load tasks from a JSON file."""
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(tasks: list[dict[str, Any]], path: Path = DEFAULT_FILE) -> None:
    """Persist tasks to a JSON file."""
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(title: str, path: Path = DEFAULT_FILE) -> dict[str, Any]:
    """Add a new task and return it."""
    clean = title.strip()
    if not clean:
        raise ValueError("Task title cannot be empty.")
    tasks = load_tasks(path)
    next_id = max((task["id"] for task in tasks), default=0) + 1
    task = {"id": next_id, "title": clean, "done": False}
    tasks.append(task)
    save_tasks(tasks, path)
    return task


def complete_task(task_id: int, path: Path = DEFAULT_FILE) -> dict[str, Any]:
    """Mark a task as completed by ID."""
    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks, path)
            return task
    raise KeyError(f"Task #{task_id} not found.")


def delete_task(task_id: int, path: Path = DEFAULT_FILE) -> dict[str, Any]:
    """Delete a task by ID and return the removed task."""
    tasks = load_tasks(path)
    for idx, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(idx)
            save_tasks(tasks, path)
            return removed
    raise KeyError(f"Task #{task_id} not found.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Simple CLI To-Do List")
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="Path to tasks JSON file")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a new task")
    add_p.add_argument("title", help="Task description")

    sub.add_parser("list", help="List all tasks")

    done_p = sub.add_parser("done", help="Mark a task complete")
    done_p.add_argument("id", type=int, help="Task ID")

    del_p = sub.add_parser("delete", help="Delete a task")
    del_p.add_argument("id", type=int, help="Task ID")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    try:
        if args.command == "add":
            task = add_task(args.title, args.file)
            print(f"Added #{task['id']}: {task['title']}")
        elif args.command == "list":
            tasks = load_tasks(args.file)
            if not tasks:
                print("No tasks yet.")
                return
            for task in tasks:
                status = "x" if task["done"] else " "
                print(f"[{status}] #{task['id']} {task['title']}")
        elif args.command == "done":
            task = complete_task(args.id, args.file)
            print(f"Completed #{task['id']}: {task['title']}")
        elif args.command == "delete":
            task = delete_task(args.id, args.file)
            print(f"Deleted #{task['id']}: {task['title']}")
    except (ValueError, KeyError) as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()
