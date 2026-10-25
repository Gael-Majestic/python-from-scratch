# Lecture 25 - type hints, docstrings and readable style.
# Run:  python lectures/25-testing-and-final-project/examples/type_hints_and_style.py

from __future__ import annotations

from dataclasses import dataclass


# BEFORE: works, but the reader must guess what goes in and what comes out
def f(d, t):
    r = []
    for k in d:
        if d[k] >= t:
            r.append(k)
    return r


# AFTER: the same logic, with a clear name, type hints, a docstring and descriptive variables
def students_at_or_above(marks: dict[str, int], threshold: int) -> list[str]:
    """Return the names of the students whose mark is at least the threshold."""
    return [name for name, mark in marks.items() if mark >= threshold]


marks = {"Amara": 82, "Ben": 47, "Chen": 91}
print(f"f(marks, 50)                       -> {f(marks, 50)}")
print(f"students_at_or_above(marks, 50)    -> {students_at_or_above(marks, 50)}")


@dataclass
class Book:
    title: str
    pages: int
    rating: float | None = None  # "a float, or None if not rated yet"


def average_rating(books: list[Book]) -> float | None:
    """Average rating of the rated books, or None if none is rated."""
    ratings = [book.rating for book in books if book.rating is not None]
    return sum(ratings) / len(ratings) if ratings else None


library = [Book("Dune", 412, 4.5), Book("Things Fall Apart", 209), Book("The Hobbit", 310, 4.0)]
print(f"\naverage_rating(...) -> {average_rating(library)}")
print(f"average_rating([])  -> {average_rating([])}")

print(
    "\nType hints are read by people, editors and checkers such as mypy; Python itself does not enforce them:"
)
print(f"  students_at_or_above.__annotations__ = {students_at_or_above.__annotations__}")
print("  students_at_or_above({'X': 5}, '3') would only fail when it compares an int with a str")
print("  -> run 'mypy yourfile.py' to find such mistakes before the program runs")

help_text = students_at_or_above.__doc__
print(f"\nThe docstring, shown by help(): {help_text!r}")

assert f(marks, 50) == students_at_or_above(marks, 50) == ["Amara", "Chen"]
assert average_rating(library) == 4.25 and average_rating([]) is None
