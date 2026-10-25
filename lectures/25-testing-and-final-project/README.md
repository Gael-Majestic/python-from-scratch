# Lecture 25 · Testing, good code, and the final project

## In this lecture you will learn

- why and how to **test** your code, first with `assert`, then with **pytest**;
- what to test: normal cases, **edge cases** and errors;
- **test-driven development**: writing the test before the code;
- **type hints**, docstrings and style: code that others (and future you) can read;
- how all of the course comes together in a **final project**: a command-line to-do app with tests.

## 1. Why test?

Every time you change a program, you might break something that used to work. Checking everything by hand,
every time, is slow and unreliable, so nobody does it. **Automated tests** are small programs that check your
program, and they run in seconds, as often as you like.

Tests also:

- **document** what the code is supposed to do (a test named `test_empty_list_raises` is a specification);
- **give you courage to change code**: refactor, run the tests, and if they pass you broke nothing;
- **find bugs early**, when they are cheap: before users meet them.

## 2. From `assert` to pytest

You have used `assert` throughout the course: `assert average([2, 4, 6]) == 4` does nothing if the
condition is true and raises `AssertionError` if it is false. A **test** is simply a function full of such
checks:

```python
# test_stats.py
from stats import average


def test_average_of_three_numbers():
    assert average([2, 4, 6]) == 4


def test_average_of_one_number():
    assert average([7]) == 7
```

**pytest** (install with `pip install pytest`) finds every file named `test_*.py`, runs every function named
`test_*`, and reports the results:

```console
$ pytest -v
test_stats.py::test_average_of_three_numbers PASSED
test_stats.py::test_average_of_one_number PASSED
========================= 2 passed in 0.01s =========================
```

When a test fails, pytest shows the values involved:

```console
    def test_average_of_three_numbers():
>       assert average([2, 4, 6]) == 4
E       assert 3.0 == 4
E        +  where 3.0 = average([2, 4, 6])
```

Read it like a traceback (lecture 17): which test, which line, and what the values actually were.

Three pytest tools you will use constantly:

```python
import pytest


def test_empty_list_raises():  # expecting an exception
    with pytest.raises(ValueError):
        average([])


@pytest.mark.parametrize(
    "text, expected",
    [  # one test, many cases
        ("banana", 3),
        ("", 0),
        ("RHYTHM", 0),
    ],
)
def test_count_vowels(text, expected):
    assert count_vowels(text) == expected


def test_save_and_load(tmp_path):  # a fixture: pytest gives you a temporary folder
    path = tmp_path / "data.json"
    ...
```

## 3. What to test

For each function, think of three kinds of case (lecture 14's edge cases):

| Kind | Example for `average` |
|---|---|
| **normal** cases | `[2, 4, 6]` → 4 |
| **edge** cases: empty, one item, zero, negative, very large, boundaries of every condition | `[7]` → 7, `[-1, 1]` → 0 |
| **errors**: invalid input should fail clearly | `[]` → `ValueError` |

Good tests are **small** (one behaviour each), **independent** (no test relies on another having run), **fast**,
and **named after what they check**: when `test_withdraw_more_than_balance_raises` fails, you know what broke
without reading it.

## 4. Test-driven development

**TDD** turns testing into a way of designing code: write the test **first**, watch it fail, write just enough
code to make it pass, then clean up.

```mermaid
flowchart LR
    R["RED<br/>write a test for the next<br/>small behaviour; it fails"] --> G["GREEN<br/>write the simplest code<br/>that makes it pass"]
    G --> F["REFACTOR<br/>improve the code;<br/>the tests stay green"]
    F --> R
```

Writing the test first forces you to decide what the function should do (inputs, outputs, errors) before
thinking about how. Exercise 6 practises this cycle.

## 5. Code that people can read

Code is read far more often than it is written. Habits that make it readable:

- **Names** that say what things are: `students_at_or_above(marks, threshold)` instead of `f(d, t)`.
- **Small functions** that do one thing (lecture 12), and classes with one responsibility (lecture 23).
- **Docstrings** for every function and class: what goes in, what comes out, what can go wrong.
- **Type hints**: annotations that say which types a function expects and returns:

  ```python
  def students_at_or_above(marks: dict[str, int], threshold: int) -> list[str]: ...
  def find_user(users: dict[int, str], user_id: int) -> str | None:  # "a str, or None"
      ...
  ```

  Python does not enforce them at run time, but your editor uses them to warn you and complete code, and a
  checker such as **mypy** finds type mistakes before the program even runs.
- **Consistent style** (PEP 8). Let a tool do it: `ruff format` lays out your code, `ruff check` finds likely
  bugs. This course is checked by both on every change.
- **Refactoring**: after the tests pass, improve the structure without changing the behaviour, and run the
  tests again.

## 6. The final project: a command-line to-do app

[`project/todo.py`](project/todo.py) is a complete, small application that uses most of the course:

| Lecture | Where it appears in the project |
|---|---|
| 9, 11, 16 | the list of tasks, sorting with a key, comprehensions |
| 12, 13 | small functions with parameters and return values; `main(argv)` |
| 17 | `ValueError` and `KeyError` raised for invalid requests, caught and reported in `main` |
| 18 | the list is saved to and loaded from a JSON file; a missing file means "first run" |
| 19 | `argparse` from the standard library for the commands; `if __name__ == "__main__"` |
| 20–23 | a `Task` dataclass that protects its own rules, and a `TodoList` that owns the tasks |
| 25 | type hints, docstrings, and [`project/test_todo.py`](project/test_todo.py): 18 tests |

```mermaid
classDiagram
    TodoList "1" *-- "*" Task : owns
    class Task {
        id: int
        title: str
        priority: str
        done: bool
        __post_init__() checks the rules
    }
    class TodoList {
        add(title, priority) Task
        complete(id) Task
        remove(id) Task
        clear_done() int
        all() list
        save(path)
        load(path)$ TodoList
    }
```

Try it (from the `project` folder):

```console
$ python todo.py add "Finish the Python course" --priority high
added:   1 [ ] ! Finish the Python course
$ python todo.py add "Read about Git"
$ python todo.py done 2
$ python todo.py list
  1 [ ] ! Finish the Python course
  2 [x]   Read about Git
1 pending, 1 done
$ pytest -v          # run the project's tests
```

[`examples/todo_demo.py`](examples/todo_demo.py) runs a whole session automatically.

## Examples

- [`examples/testing_basics.py`](examples/testing_basics.py): the same tests run against a buggy and a fixed
  `median`, with a tiny test runner that shows what pytest does.
- [`examples/type_hints_and_style.py`](examples/type_hints_and_style.py): the same function before and after
  good naming, type hints and a docstring.
- [`examples/todo_demo.py`](examples/todo_demo.py): a full session with the final project.

## How to think about it

- **If it is not tested, assume it is broken.** Untested code works until the day someone changes something
  next to it.
- **When you find a bug, first write a test that shows it**, then fix it. The test makes sure it never comes
  back.
- **Write code for the reader.** Six months from now, the reader is you, and you will not remember why.

## Common mistakes

- Testing only the happy path, never the edge cases and errors.
- Tests that depend on each other or on the order they run in.
- Tests that print results for a human to check instead of asserting them.
- Leaving test files without the `test_` prefix: pytest does not find them.

## Exercises

1. **Vowel tests.** Write four test functions for `count_vowels`: a normal word, capitals, the empty string,
   a word without vowels.
2. **Catch the bug.** `average_buggy` divides by `len(numbers) + 1`. Write the test that exposes it, then the
   fixed version (raising `ValueError` for an empty list).
3. **Test an exception.** Test that `withdraw(100, 500)` raises `ValueError` (with and without `pytest.raises`).
4. **Type hints.** Add type hints to `initials(full_name)`, `word_lengths(words)` and `find_user(users,
   user_id)`, which returns a name or `None`.
5. **Extend the project.** Add a search to the to-do app (the ids of the tasks whose title contains some text,
   ignoring case), with a test.
6. **TDD.** Write three tests for `slugify(title)` (`"Python: from Scratch!"` → `"python-from-scratch"`) **before**
   implementing it; then make them pass.

Solutions: [`solutions.py`](solutions.py)

## Summary

- Tests are functions that call your code and `assert` the results; pytest runs every `test_*` function.
- Test normal cases, edge cases and errors; use `pytest.raises`, `parametrize` and fixtures like `tmp_path`.
- TDD: red, green, refactor.
- Readable code: clear names, small functions, docstrings, type hints, a formatter and a linter.
- The final project combines classes, files, errors, the standard library and tests in one application.

## Where to go next

You now know the core of Python and the habits of good programmers. The best way to keep learning is to
**build something you care about**. Some directions:

- **Automation**: rename files, process spreadsheets (`openpyxl`), send reports.
- **Data analysis**: `pandas`, `matplotlib`, Jupyter notebooks.
- **Web development**: `Flask` or `FastAPI` for web APIs, `requests` to talk to other services.
- **Version control**: learn Git and GitHub to track and share your projects (the companion course).
- Read other people's code: the Python standard library itself is well written and documented.

## Official documentation

- [`unittest`: the standard library's testing framework](https://docs.python.org/3/library/unittest.html)
- [pytest documentation: get started](https://docs.pytest.org/en/stable/getting-started.html)
- [`typing`: support for type hints](https://docs.python.org/3/library/typing.html)
- [PEP 8, the style guide](https://peps.python.org/pep-0008/) and [PEP 257, docstrings](https://peps.python.org/pep-0257/)
- [`argparse` tutorial](https://docs.python.org/3/howto/argparse.html)
- [mypy documentation](https://mypy.readthedocs.io/) and [Ruff documentation](https://docs.astral.sh/ruff/)

[Course index](../../README.md) · Previous: [Lecture 24](../24-iterators-generators-and-decorators/README.md)
