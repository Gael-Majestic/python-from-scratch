"""A command-line to-do list: the final project of the course.

It brings together most of the course:
    dataclasses and classes (lectures 20-23), lists and dicts (9, 11), JSON files (18),
    exceptions (17), functions with type hints (12, 25), the standard library's argparse (19),
    and a test suite (test_todo.py, lecture 25).

Usage (from this folder):
    python todo.py add "Buy milk" --priority high
    python todo.py list
    python todo.py done 1
    python todo.py remove 2
    python todo.py clear-done
Use --file PATH to choose where the list is stored (default: todo.json in the current folder).
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

PRIORITIES = ("low", "normal", "high")


@dataclass
class Task:
    """One thing to do."""

    id: int
    title: str
    priority: str = "normal"
    done: bool = False

    def __post_init__(self) -> None:
        """Runs after the generated __init__: protects the invariants of a task."""
        self.title = self.title.strip()
        if not self.title:
            raise ValueError("a task needs a title")
        if self.priority not in PRIORITIES:
            raise ValueError(f"priority must be one of {', '.join(PRIORITIES)}, not {self.priority!r}")

    def __str__(self) -> str:
        box = "[x]" if self.done else "[ ]"
        flag = {"high": "!", "normal": " ", "low": "."}[self.priority]
        return f"{self.id:>3} {box} {flag} {self.title}"


class TodoList:
    """Owns the tasks; every change goes through its methods."""

    def __init__(self, tasks: list[Task] | None = None) -> None:
        self._tasks: list[Task] = list(tasks or [])

    # ---------------------------------------------------------------- queries
    def __len__(self) -> int:
        return len(self._tasks)

    def all(self) -> list[Task]:
        """Pending tasks first, by priority (high first), then completed tasks."""
        order = {"high": 0, "normal": 1, "low": 2}
        return sorted(self._tasks, key=lambda t: (t.done, order[t.priority], t.id))

    def pending(self) -> list[Task]:
        return [task for task in self.all() if not task.done]

    def get(self, task_id: int) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise KeyError(f"no task with id {task_id}")

    # ---------------------------------------------------------------- changes
    def add(self, title: str, priority: str = "normal") -> Task:
        next_id = max((task.id for task in self._tasks), default=0) + 1
        task = Task(next_id, title, priority)  # Task validates the title and priority
        self._tasks.append(task)
        return task

    def complete(self, task_id: int) -> Task:
        task = self.get(task_id)
        task.done = True
        return task

    def remove(self, task_id: int) -> Task:
        task = self.get(task_id)
        self._tasks.remove(task)
        return task

    def clear_done(self) -> int:
        """Remove all completed tasks; return how many were removed."""
        before = len(self._tasks)
        self._tasks = [task for task in self._tasks if not task.done]
        return before - len(self._tasks)

    # ---------------------------------------------------------------- storage
    def save(self, path: Path) -> None:
        data = [asdict(task) for task in self._tasks]
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: Path) -> TodoList:
        """Load a list from a JSON file; a missing file means an empty list (first run)."""
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return cls()
        return cls([Task(**item) for item in data])


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="A small command-line to-do list.")
    parser.add_argument("--file", type=Path, default=Path("todo.json"), help="where the list is stored")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="add a task")
    add.add_argument("title")
    add.add_argument("--priority", choices=PRIORITIES, default="normal")

    commands.add_parser("list", help="show all tasks")
    for name in ("done", "remove"):
        command = commands.add_parser(
            name, help=f"mark a task as {name}" if name == "done" else "delete a task"
        )
        command.add_argument("id", type=int)
    commands.add_parser("clear-done", help="delete all completed tasks")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run one command. Returns the exit status: 0 for success, 1 for an error."""
    args = build_parser().parse_args(argv)
    todos = TodoList.load(args.file)
    try:
        if args.command == "add":
            print(f"added: {todos.add(args.title, args.priority)}")
        elif args.command == "list":
            tasks = todos.all()
            if not tasks:
                print("nothing to do")
            for task in tasks:
                print(task)
            print(f"{len(todos.pending())} pending, {len(tasks) - len(todos.pending())} done")
        elif args.command == "done":
            print(f"completed: {todos.complete(args.id)}")
        elif args.command == "remove":
            print(f"removed: {todos.remove(args.id)}")
        elif args.command == "clear-done":
            print(f"removed {todos.clear_done()} completed task(s)")
    except (KeyError, ValueError) as error:
        message = error.args[0] if error.args else str(error)
        print(f"error: {message}", file=sys.stderr)
        return 1
    todos.save(args.file)
    return 0


if __name__ == "__main__":
    sys.exit(main())
