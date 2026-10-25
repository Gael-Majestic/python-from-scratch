# Lecture 24 - solutions to the exercises.
# Run:  python lectures/24-iterators-generators-and-decorators/solutions.py

import functools
import itertools
from contextlib import contextmanager


# Exercise 1 - evens
def evens(limit):
    n = 0
    while n <= limit:
        yield n
        n += 2


print(f"Exercise 1: {list(evens(10))}")
assert list(evens(10)) == [0, 2, 4, 6, 8, 10]


# Exercise 2 - take n items from any iterable (even an infinite one)
def take(n, iterable):
    count = 0
    for item in iterable:
        if count == n:
            return  # ends the generator
        yield item
        count += 1


print(f"Exercise 2: {list(take(4, itertools.count(100)))}, {list(take(10, 'abc'))}")
assert list(take(4, itertools.count(100))) == [100, 101, 102, 103] and list(take(10, "abc")) == [
    "a",
    "b",
    "c",
]


# Exercise 3 - chunks
def chunks(items, size):
    chunk = []
    for item in items:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk:  # the last, shorter chunk
        yield chunk


print(f"Exercise 3: {list(chunks(range(1, 8), 3))}")
assert list(chunks(range(1, 8), 3)) == [[1, 2, 3], [4, 5, 6], [7]] and list(chunks([], 3)) == []


# Exercise 4 - count calls
def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


@count_calls
def square(x):
    return x * x


results = [square(n) for n in range(5)]
print(f"Exercise 4: square was called {square.calls} times")
assert square.calls == 5 and results[-1] == 16


# Exercise 5 - validation decorator
def positive_args(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        for arg in args:
            if isinstance(arg, (int, float)) and arg < 0:
                raise ValueError(f"{func.__name__}() got a negative argument: {arg}")
        return func(*args, **kwargs)

    return wrapper


@positive_args
def rectangle_area(width, height):
    return width * height


print(f"Exercise 5: rectangle_area(3, 4) = {rectangle_area(3, 4)}")
try:
    rectangle_area(3, -4)
except ValueError as error:
    print(f"  rectangle_area(3, -4) -> ValueError: {error}")

# Exercise 6 - a context manager that always records the exit
events = []


@contextmanager
def indented(log):
    log.append("enter")
    try:
        yield
    finally:
        log.append("exit")


with indented(events):
    events.append("body")
try:
    with indented(events):
        raise RuntimeError("boom")
except RuntimeError:
    events.append("handled")
print(f"Exercise 6: {events}")
assert events == ["enter", "body", "exit", "enter", "exit", "handled"]

print("\nAll lecture 24 solutions check out.")
