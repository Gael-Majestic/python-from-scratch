# Lecture 25 - solutions to the exercises.
#
# The tests are written as pytest-style test_ functions. In a real project they would live in a file
# called test_something.py and you would run "pytest". Here, a few lines at the bottom run them so that
# this file checks itself without needing pytest.
#
# Run:  python lectures/25-testing-and-final-project/solutions.py

from __future__ import annotations

import re
import sys
from pathlib import Path


# Exercise 1 - tests for count_vowels, including edge cases
def count_vowels(text: str) -> int:
    return sum(1 for ch in text.lower() if ch in "aeiou")


def test_count_vowels_simple():
    assert count_vowels("banana") == 3


def test_count_vowels_ignores_case():
    assert count_vowels("AEIOU") == 5


def test_count_vowels_empty_string():
    assert count_vowels("") == 0


def test_count_vowels_no_vowels():
    assert count_vowels("rhythm") == 0


# Exercise 2 - tests reveal the bug; the fix
def average_buggy(numbers: list[float]) -> float:
    return sum(numbers) / (len(numbers) + 1)  # off by one


def average(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("average of an empty list")
    return sum(numbers) / len(numbers)


def test_average_of_three():
    assert average([2, 4, 6]) == 4


def test_buggy_average_is_caught():
    assert average_buggy([2, 4, 6]) != 4  # the same test would FAIL for the buggy version


# Exercise 3 - testing that an exception is raised
def withdraw(balance: float, amount: float) -> float:
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount


def test_withdraw_too_much_raises():
    # with pytest:  with pytest.raises(ValueError, match="insufficient"): withdraw(100, 500)
    try:
        withdraw(100, 500)
    except ValueError as error:
        assert "insufficient" in str(error)
    else:
        raise AssertionError("expected ValueError")


# Exercise 4 - type hints
def initials(full_name: str) -> str:
    return ".".join(part[0].upper() for part in full_name.split()) + "."


def word_lengths(words: list[str]) -> dict[str, int]:
    return {word: len(word) for word in words}


def find_user(users: dict[int, str], user_id: int) -> str | None:
    return users.get(user_id)


def test_hinted_functions():
    assert initials("kalala gael kapia") == "K.G.K."
    assert word_lengths(["hi", "there"]) == {"hi": 2, "there": 5}
    assert find_user({1: "Amara"}, 2) is None


# Exercise 5 - extend the to-do app with a search, and test it
sys.path.insert(0, str(Path(__file__).resolve().parent / "project"))
from todo import TodoList  # noqa: E402 - imported after adding the project folder to sys.path


def search(todos: TodoList, text: str) -> list[int]:
    """Ids of the tasks whose title contains text (ignoring case)."""
    return [task.id for task in todos.all() if text.lower() in task.title.lower()]


def test_search_finds_matching_titles():
    todos = TodoList()
    todos.add("Buy milk")
    todos.add("Read a book")
    todos.add("Buy bread")
    assert sorted(search(todos, "buy")) == [1, 3]
    assert search(todos, "swim") == []


# Exercise 6 - test-driven development: the tests were written FIRST, then slugify
def test_slugify_lowercases_and_joins_words():
    assert slugify("Hello World") == "hello-world"


def test_slugify_removes_punctuation():
    assert slugify("Python: from Scratch!") == "python-from-scratch"


def test_slugify_collapses_spaces():
    assert slugify("  many   spaces  ") == "many-spaces"


def slugify(title: str) -> str:
    """'Python: from Scratch!' -> 'python-from-scratch' (for URLs and file names)."""
    words = re.findall(r"[a-z0-9]+", title.lower())  # runs of letters and digits
    return "-".join(words)


# ---------------------------------------------------------------- run every test_ function above
tests = [obj for name, obj in list(globals().items()) if name.startswith("test_") and callable(obj)]
for test in tests:
    test()
    print(f"PASS  {test.__name__}")
print(f"\nAll {len(tests)} tests passed. All lecture 25 solutions check out.")
