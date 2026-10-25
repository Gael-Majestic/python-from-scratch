# Lecture 24 - closures, decorators and context managers.
# Run:  python lectures/24-iterators-generators-and-decorators/examples/decorators_and_context_managers.py

import functools
import time
from contextlib import contextmanager


# --- closures: inner functions that remember the enclosing variables
def make_multiplier(factor):
    def multiply(x):
        return x * factor  # factor is remembered after make_multiplier has returned

    return multiply


double, triple = make_multiplier(2), make_multiplier(3)
print(f"closures: double(5) = {double(5)}, triple(5) = {triple(5)}")


# --- a decorator written by hand, then with @
def timed(func):
    @functools.wraps(func)  # keep the original __name__ and docstring
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)  # the original function (the "gift")
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"  [timed] {func.__name__}{args} took {elapsed_ms:.2f} ms")
        return result  # do not forget to hand back the result

    return wrapper


def slow_sum(n):
    """Add the numbers below n."""
    return sum(range(n))


print("\nWithout the @ syntax: slow_sum = timed(slow_sum)")
timed_sum = timed(slow_sum)
print(f"  result: {timed_sum(1_000_000):,}")


@timed  # exactly the same as: squares = timed(squares)
def squares(n):
    """Return the squares of 0..n-1."""
    return [i * i for i in range(n)]


print("\nWith @timed:")
print(f"  result: {squares(5)}")
print(f"  the wrapper kept the name and docstring: {squares.__name__!r}, {squares.__doc__!r}")


# --- a decorator with state: counting calls
def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


@count_calls
def greet(name):
    return f"Hello, {name}"


for name in ["Amara", "Ben", "Chen"]:
    greet(name)
print(f"\ncount_calls: greet was called {greet.calls} times")


# --- a decorator that retries a flaky operation
def retry(times):
    def decorator(func):  # retry(3) RETURNS the decorator: a decorator factory
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as error:
                    print(f"  [retry] attempt {attempt} failed: {error}")
            raise ConnectionError(f"gave up after {times} attempts")

        return wrapper

    return decorator


failures_left = 2


@retry(times=3)
def fetch_data():
    global failures_left
    if failures_left > 0:
        failures_left -= 1
        raise ConnectionError("server busy")
    return "data"


print("\nretry(times=3):")
print(f"  fetch_data() -> {fetch_data()!r}")


# --- a context manager
log = []


@contextmanager
def stopwatch(label):
    log.append(f"enter {label}")
    start = time.perf_counter()
    try:
        yield  # the body of the with block runs here
    finally:  # runs even if the body raises
        log.append(f"exit {label} after {time.perf_counter() - start:.3f} s")


print("\nA context manager:")
with stopwatch("counting"):
    total = sum(range(100_000))
try:
    with stopwatch("failing"):
        raise ValueError("something went wrong inside the with block")
except ValueError:
    pass
for line in log:
    print(f"  {line}")

assert (double(5), triple(5)) == (10, 15) and squares(3) == [0, 1, 4] and greet.calls == 3
assert fetch_data.__name__ == "fetch_data" and log[2] == "enter failing" and log[3].startswith("exit failing")
