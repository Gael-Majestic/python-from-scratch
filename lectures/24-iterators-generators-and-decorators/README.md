# Lecture 24 · Iterators, generators and decorators

## In this lecture you will learn

- what a `for` loop really does: the **iteration protocol** (`iter`, `next`, `StopIteration`);
- how to make your own objects work in `for` loops;
- **generators**: functions that `yield` values one at a time, pausing in between;
- **lazy pipelines** and infinite sequences;
- **closures** and **decorators**: functions that wrap other functions;
- **context managers**: what `with` does, and how to write your own.

## 1. What a `for` loop really does

```python
for mark in [67, 82, 91]:
    print(mark)
```

Behind the scenes, Python does this:

```python
iterator = iter([67, 82, 91])  # 1. ask the list for an ITERATOR
while True:
    try:
        mark = next(iterator)  # 2. ask the iterator for the next value
    except StopIteration:  # 3. the iterator says "no more values"
        break
    print(mark)
```

```text
 iterable (the list)                    iterator (a bookmark that remembers where it is)
 [67, 82, 91]   ── iter() ──►   ┌───────────────┐   next() → 67
                                │ position ──►  │   next() → 82
                                └───────────────┘   next() → 91
                                                    next() → raises StopIteration: the loop ends
```

- An **iterable** is anything you can loop over (list, string, dict, file, range): `iter(x)` works on it.
- An **iterator** produces the values one by one with `next()`, and remembers its position. When it is
  exhausted, it raises `StopIteration`.

This protocol is why `for` works on so many different types, and why a file can be read line by line
without loading it all into memory.

## 2. Making your own objects iterable

A class becomes iterable by defining `__iter__` (lecture 21). The easiest way is to make `__iter__` a
**generator** (next section), or to return the iterator of a collection it holds:

```python
class Playlist:
    def __init__(self, songs):
        self._songs = list(songs)

    def __iter__(self):
        return iter(self._songs)  # delegate to the list's iterator


for song in Playlist(["A", "B"]):  # works
    print(song)
```

## 3. Generators: `yield`

A **generator function** is a function containing `yield`. Calling it does **not** run it; it returns a
generator object. Each `next()` runs the function **until the next `yield`**, hands out that value, and
**pauses** there, keeping all its local variables, until the next `next()`:

```python
def countdown(n):
    print("starting")
    while n > 0:
        yield n  # hand out n and PAUSE here
        n -= 1  # resumes here on the next next()
    print("finished")


gen = countdown(3)  # nothing printed yet: the body has not started
next(gen)  # prints "starting", returns 3
next(gen)  # returns 2
next(gen)  # returns 1
next(gen)  # prints "finished", raises StopIteration
```

```text
  caller                         generator body
  ──────                         ──────────────
  next(gen)  ──────────────────► print("starting"); n = 3
             ◄── 3 ────────────  yield n           (paused, n remembered)
  next(gen)  ──────────────────► n -= 1  → n = 2
             ◄── 2 ────────────  yield n           (paused)
  next(gen)  ──────────────────► n -= 1  → n = 1
             ◄── 1 ────────────  yield n           (paused)
  next(gen)  ──────────────────► n -= 1, loop ends, print("finished")
             ◄── StopIteration   (the function returned)
```

Usually you just loop: `for n in countdown(3): ...`. Compared with building and returning a list, a
generator:

- produces values **lazily**, only when asked, so it uses almost no memory;
- can start giving results immediately, before computing all of them;
- can even be **infinite** (`while True: yield ...`), as long as the caller stops asking.

The generator expressions of lecture 16 (`(x * x for x in items)`) are a short form of the same idea.

## 4. Pipelines

Generators chain naturally: each stage pulls values from the previous one, one at a time. Processing a huge log
file line by line:

```python
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\n")


def errors_only(lines):
    for line in lines:
        if "ERROR" in line:
            yield line


def messages(lines):
    for line in lines:
        yield line.split(" ", 2)[2]


for message in messages(errors_only(read_lines("server.log"))):
    print(message)
```

```text
 read_lines ──► errors_only ──► messages ──► for loop
   one line       passes it on     extracts       prints it
   at a time      only if ERROR    the message
```

At no point is the whole file in memory: a 10 GB log is processed with the memory of a single line.
`itertools.islice(gen, 10)` takes the first ten values of any iterator, which is how you use an infinite
generator safely.

## 5. Closures: functions that remember

A function can be defined **inside** another function. The inner function can use the outer function's
variables, and it **remembers them** even after the outer function has returned. This is a **closure**:

```python
def make_multiplier(factor):
    def multiply(x):
        return x * factor  # factor comes from the enclosing function (the E in LEGB, lecture 13)

    return multiply  # return the function itself, not a call


double = make_multiplier(2)
triple = make_multiplier(3)
double(5), triple(5)  # (10, 15)
```

## 6. Decorators: wrapping a function

A **decorator** is a function that takes a function and returns a new function that **wraps** it, adding
behaviour before and/or after, without changing the original's code. Think of wrapping a gift: the gift is
unchanged, but now it comes with paper and a card.

```python
import functools, time


def timed(func):
    @functools.wraps(func)  # keep the original name and docstring
    def wrapper(*args, **kwargs):  # accept any arguments (lecture 13)
        start = time.perf_counter()
        result = func(*args, **kwargs)  # call the original function
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed * 1000:.1f} ms")
        return result  # hand back the original result

    return wrapper


@timed
def slow_sum(n):
    return sum(range(n))
```

```text
  @timed
  def slow_sum(n): ...         is exactly the same as         slow_sum = timed(slow_sum)

  calling slow_sum(10**6):
     wrapper ──► start the clock
             ──► original slow_sum(10**6)   (the gift)
             ──► stop the clock, print the time
             ──► return the result
```

The `@decorator` line is just a short way to write `func = decorator(func)`. You have already used
decorators written by others: `@property` and `@classmethod` (lecture 21), `@dataclass`, `@abstractmethod`
(lecture 22) and `@functools.lru_cache` (lecture 15). Typical uses: timing, logging, caching, checking
permissions, retrying failed operations.

## 7. Context managers: what `with` does

`with open(...) as f:` (lecture 18) guarantees that the file is closed. Any object with `__enter__` and
`__exit__` methods can be used with `with`: Python calls `__enter__` at the start and `__exit__` at the end,
**even if an exception happens**. The easiest way to write one is with a generator and
`contextlib.contextmanager`:

```python
from contextlib import contextmanager


@contextmanager
def stopwatch(label):
    start = time.perf_counter()
    try:
        yield  # the body of the with block runs here
    finally:
        print(f"{label}: {time.perf_counter() - start:.3f} s")


with stopwatch("loading"):
    data = load_everything()
```

Everything before `yield` is the "enter" part, everything after it (in `finally`) the "exit" part.

## Examples

- [`examples/iteration_protocol.py`](examples/iteration_protocol.py): `iter` and `next` by hand, a `for` loop
  rewritten as a `while` loop, and an iterable class.
- [`examples/generators.py`](examples/generators.py): watching a generator pause and resume, a lazy pipeline
  over log lines, and an infinite generator used with `islice`.
- [`examples/decorators_and_context_managers.py`](examples/decorators_and_context_managers.py): closures,
  timing, counting and retry decorators, and a context manager.

## How to think about it

- **"Do I need all the values at once?"** If not, a generator is often simpler and lighter than building a list.
- **A generator is a paused function.** Read it like a normal function, with `yield` meaning "hand this out and
  wait".
- **A decorator is a function that returns a function.** Write the wrapper first as a normal function that
  calls the original, then turn it into a decorator.

## Common mistakes

- Expecting a generator function to run when called (it only runs when values are requested).
- Looping over the same generator twice (the second loop gets nothing; it is exhausted).
- A decorator's wrapper that forgets to `return` the original result (the decorated function returns `None`).
- Forgetting `functools.wraps`, so the decorated function loses its name and docstring.

## Exercises

1. **Evens.** A generator `evens(limit)` yielding the even numbers from 0 up to `limit`.
2. **Take.** A generator `take(n, iterable)` yielding the first `n` items of any iterable (even infinite).
3. **Chunks.** A generator `chunks(items, size)` yielding lists of `size` items (`[1..7]`, 3 →
   `[1, 2, 3]`, `[4, 5, 6]`, `[7]`).
4. **Count calls.** A decorator `count_calls` that counts how many times a function has been called, in an
   attribute `wrapper.calls`.
5. **Validation decorator.** A decorator `positive_args` that raises `ValueError` if any positional argument is
   a negative number.
6. **Context manager.** A context manager `indented(log)` that appends `"enter"` to a list on entry and `"exit"`
   on exit, even when the body raises an exception.

Solutions: [`solutions.py`](solutions.py)

## Summary

- `for` uses `iter()` and `next()` until `StopIteration`; iterables give iterators.
- Make a class iterable with `__iter__`.
- Generator functions `yield` values lazily, pausing between them; they save memory, chain into pipelines and
  can be infinite.
- Closures are inner functions that remember enclosing variables.
- Decorators wrap functions: `@deco` means `func = deco(func)`; use `functools.wraps`.
- `with` calls `__enter__`/`__exit__`; write context managers with `@contextmanager`.

## Official documentation

- [The Python Tutorial, 9.8. Iterators](https://docs.python.org/3/tutorial/classes.html#iterators) and
  [9.9. Generators](https://docs.python.org/3/tutorial/classes.html#generators)
- [Glossary: decorator](https://docs.python.org/3/glossary.html#term-decorator),
  [iterator](https://docs.python.org/3/glossary.html#term-iterator),
  [generator](https://docs.python.org/3/glossary.html#term-generator)
- [`functools.wraps`](https://docs.python.org/3/library/functools.html#functools.wraps),
  [`itertools`](https://docs.python.org/3/library/itertools.html)
- [`contextlib.contextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager)

[Course index](../../README.md) · Previous: [Lecture 23](../23-oop-composition-and-design/README.md) ·
Next: [Lecture 25 · Testing and good code, final project](../25-testing-and-final-project/README.md)
