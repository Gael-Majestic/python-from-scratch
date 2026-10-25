"""Tests for the to-do app. Run them with:  pytest lectures/25-testing-and-final-project/project

Each test function checks one behaviour. Names say what is expected, so a failing test's name already
tells you what broke.
"""

import pytest
from todo import Task, TodoList, main


# ------------------------------------------------------------------ Task
def test_a_new_task_is_not_done():
    assert Task(1, "Buy milk").done is False


def test_task_title_is_stripped():
    assert Task(1, "  Buy milk  ").title == "Buy milk"


@pytest.mark.parametrize("title", ["", "   "])
def test_task_needs_a_title(title):
    with pytest.raises(ValueError, match="title"):
        Task(1, title)


@pytest.mark.parametrize("priority", ["low", "normal", "high"])
def test_valid_priorities_are_accepted(priority):
    assert Task(1, "x", priority).priority == priority


def test_invalid_priority_is_rejected():
    with pytest.raises(ValueError, match="priority"):
        Task(1, "x", "urgent")


# ------------------------------------------------------------------ TodoList
def test_ids_count_up_from_one():
    todos = TodoList()
    assert [todos.add(t).id for t in ("a", "b", "c")] == [1, 2, 3]


def test_ids_are_not_reused_after_a_removal_of_the_last_task():
    todos = TodoList()
    todos.add("a")
    todos.add("b")
    todos.remove(1)
    assert todos.add("c").id == 3


def test_complete_marks_the_task_done():
    todos = TodoList()
    todos.add("a")
    todos.complete(1)
    assert todos.get(1).done and todos.pending() == []


def test_unknown_id_raises_key_error():
    with pytest.raises(KeyError):
        TodoList().complete(42)


def test_listing_order_is_pending_by_priority_then_done():
    todos = TodoList()
    todos.add("low one", "low")
    todos.add("high one", "high")
    todos.add("normal one")
    todos.complete(2)
    assert [t.title for t in todos.all()] == ["normal one", "low one", "high one"]


def test_clear_done_removes_only_completed_tasks():
    todos = TodoList()
    for title in ("a", "b", "c"):
        todos.add(title)
    todos.complete(1)
    todos.complete(3)
    assert todos.clear_done() == 2
    assert [t.title for t in todos.all()] == ["b"]


# ------------------------------------------------------------------ storage
def test_save_and_load_round_trip(tmp_path):  # tmp_path: a fresh temporary folder from pytest
    path = tmp_path / "todo.json"
    todos = TodoList()
    todos.add("Buy milk", "high")
    todos.complete(todos.add("Call home").id)
    todos.save(path)
    loaded = TodoList.load(path)
    assert [(t.id, t.title, t.priority, t.done) for t in loaded.all()] == [
        (1, "Buy milk", "high", False),
        (2, "Call home", "normal", True),
    ]


def test_loading_a_missing_file_gives_an_empty_list(tmp_path):
    assert len(TodoList.load(tmp_path / "nothing.json")) == 0


# ------------------------------------------------------------------ command line
def test_command_line_session(tmp_path, capsys):  # capsys captures what the program prints
    store = ["--file", str(tmp_path / "todo.json")]
    assert main([*store, "add", "Write report", "--priority", "high"]) == 0
    assert main([*store, "add", "Water plants"]) == 0
    assert main([*store, "done", "2"]) == 0
    assert main([*store, "list"]) == 0
    output = capsys.readouterr().out
    assert "1 [ ] ! Write report" in output and "2 [x]   Water plants" in output
    assert "1 pending, 1 done" in output


def test_command_line_error_returns_1(tmp_path, capsys):
    assert main(["--file", str(tmp_path / "todo.json"), "done", "7"]) == 1
    assert "no task with id 7" in capsys.readouterr().err
