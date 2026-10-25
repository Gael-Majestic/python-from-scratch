# Lecture 16 · Comprehensions and functional tools

## In this lecture you will learn

- **list comprehensions**: building a list in one readable line, and how each one maps onto a `for` loop;
- comprehensions with a **filter**, and **dict** and **set** comprehensions;
- **generator expressions**, which produce values one at a time and save memory;
- `lambda`, and sorting, `min` and `max` with a **key**;
- `any` and `all`, and passing **functions as values**.

## 1. List comprehensions

A very common loop builds a new list from an old one:

```python
squares = []
for n in range(1, 6):
    squares.append(n * n)
# [1, 4, 9, 16, 25]
```

A **list comprehension** says the same in one line:

```python
squares = [n * n for n in range(1, 6)]
```

Read it as "**a list of `n * n`, for each `n` in `range(1, 6)`**". The parts map directly onto the loop:

```text
 squares = [ n * n          for n in range(1, 6) ]
             ───┬─          ────────┬─────────
                │                   └── the for line of the loop
                └── what gets appended each round

 squares = []
 for n in range(1, 6):        ◄── the same for line
     squares.append(n * n)    ◄── the same expression
```

## 2. Adding a filter

An `if` at the end keeps only some items:

```python
marks = [67, 45, 82, 91, 38]
passed = [m for m in marks if m >= 50]  # [67, 82, 91]
```

```text
 passed = [ m     for m in marks     if m >= 50 ]
            │     ───────┬──────     ────┬─────
            │            │               └── only when this is true
            │            └── for each item
            └── keep the item (or a transformed version: m + 5, str(m), ...)
```

The equivalent loop is `for m in marks:` / `if m >= 50:` / `passed.append(m)`. The order of the parts is
the same as in the loop, except that the "what to keep" moves to the front.

Transform **and** filter together: `[name.upper() for name in names if len(name) > 3]`.

Choosing a value instead of filtering uses the conditional expression from lecture 6, placed **before**
the `for`: `["pass" if m >= 50 else "fail" for m in marks]`.

## 3. Dict and set comprehensions

The same idea with curly brackets:

```python
lengths = {word: len(word) for word in ["cat", "giraffe", "ox"]}  # {'cat': 3, 'giraffe': 7, 'ox': 2}
initials = {name[0] for name in ["Amara", "Ben", "Anele"]}  # {'A', 'B'}
prices_with_vat = {item: price * 1.15 for item, price in prices.items()}
```

## 4. When not to use a comprehension

Comprehensions are for **building a collection**. Use a normal loop when:

- the body needs several statements, or `print`, or has side effects;
- the logic needs more than one simple condition (two `for` and an `if` in one line is about the limit of
  readability);
- you would need to explain it in a comment longer than the line itself.

Readable code beats short code. `[[row[i] for row in grid] for i in range(len(grid[0]))]` (transposing a
grid) is correct but takes most readers a minute; a two-level loop may be kinder.

## 5. Generator expressions

Replace the square brackets with round brackets and you get a **generator expression**: it does not build
the list, it produces the values **one at a time, when asked**:

```python
total = sum(n * n for n in range(1_000_000))  # no list of a million numbers is ever stored
```

```text
 list comprehension    [n*n for ...]  → builds ALL the values first, keeps them in memory
 generator expression  (n*n for ...)  → produces the next value only when sum() asks for it
```

Use a generator expression when you only need to go through the values once (to sum them, find the
maximum, check a condition); use a list when you need to keep them, index them or go through them
several times. Lecture 24 explains generators fully.

## 6. Functions as values, `lambda`, and keys

In Python a function is a value like any other: you can store it in a variable, put it in a list, and
**pass it to another function**.

```python
def shout(text):
    return text.upper() + "!"


action = shout  # no brackets: the function itself, not a call
action("hello")  # 'HELLO!'
```

Several built-ins take a function as a `key` argument and call it on each item to decide the order:

```python
words = ["banana", "Kiwi", "apple", "fig"]
sorted(words)  # ['Kiwi', 'apple', 'banana', 'fig']   (capitals sort first)
sorted(words, key=str.lower)  # ['apple', 'banana', 'fig', 'Kiwi']   (ignore case)
sorted(words, key=len)  # ['fig', 'Kiwi', 'apple', 'banana']   (by length)
max(words, key=len)  # 'banana'
```

A **`lambda`** is a small function without a name, written in one expression; it is handy for keys:

```python
students = [("Amara", 82), ("Ben", 67), ("Chen", 91)]
sorted(students, key=lambda s: s[1], reverse=True)  # by mark, highest first
# lambda s: s[1]   is the same as   def mark_of(s): return s[1]
```

To sort by several criteria, return a tuple from the key: `key=lambda p: (p["category"], -p["price"])`
sorts by category, then by price from highest to lowest.

`map(function, items)` and `filter(function, items)` apply a function to every item or keep the items for
which it returns true. They come from functional programming; in Python, comprehensions usually say the
same thing more clearly: `[f(x) for x in items]`, `[x for x in items if test(x)]`.

## 7. `any` and `all`

- `any(iterable)`: `True` if **at least one** item is true.
- `all(iterable)`: `True` if **every** item is true.

With a generator expression they read like English, and they stop as soon as the answer is known:

```python
any(m < 50 for m in marks)  # did anyone fail?
all(len(pw) >= 8 for pw in passwords)  # are all passwords long enough?
```

## Examples

- [`examples/comprehension_vs_loop.py`](examples/comprehension_vs_loop.py): each comprehension next to its
  equivalent loop, checked to give the same result.
- [`examples/sorting_with_keys.py`](examples/sorting_with_keys.py): `sorted`, `min` and `max` with keys and
  `lambda`, including multi-criteria sorting.
- [`examples/generators_any_all.py`](examples/generators_any_all.py): memory used by a list versus a
  generator, `any`/`all`, and functions passed as values.

## How to think about it

- **Write the loop first, then fold it.** If it is "start empty, loop, maybe test, append", it can become a
  comprehension. If it does more, keep the loop.
- **Say it aloud**: "the squares of n for n in range 10 if n is even". If the sentence is clumsy, so is the
  comprehension.
- **A key function answers "what should I compare?"** for each item.

## Common mistakes

- Putting the filter `if` in the wrong place: `[x for x in items if x > 0 else 0]` is a syntax error;
  choosing a value goes before `for`: `[x if x > 0 else 0 for x in items]`.
- Using a comprehension only for its side effects: `[print(x) for x in items]` builds a useless list of
  `None`. Use a loop.
- Calling the key function instead of passing it: `sorted(words, key=len())`.
- Reusing a generator: once it has produced all its values, it is empty.

## Exercises

1. **Squares of the even numbers** from 1 to 20, with a list comprehension.
2. **Word lengths.** A dict comprehension mapping each word of a sentence to its length.
3. **First letters.** A set comprehension of the distinct first letters of a list of names (uppercase).
4. **Sort products** (`name`, `category`, `price`) by category A→Z, then by price high→low.
5. **Flatten** a matrix `[[1, 2], [3, 4], [5, 6]]` into `[1, 2, 3, 4, 5, 6]` with one comprehension.
6. **Validate.** Using `all` and `any`: are all marks between 0 and 100? Is any mark a distinction (≥ 75)?
7. **Rewrite** `list(map(lambda x: x * 2, filter(lambda x: x % 3 == 0, range(20))))` as a comprehension.

Solutions: [`solutions.py`](solutions.py)

## Summary

- `[expr for x in items if condition]` builds a list; dict `{k: v for ...}` and set `{x for ...}` too.
- Each comprehension is a folded "start empty, loop, test, append" loop.
- `(expr for ...)` is a generator expression: lazy, memory-light, single use.
- Functions are values; pass them as `key=` to `sorted`, `min`, `max`; `lambda` makes a quick one.
- `any` / `all` answer "at least one?" / "every one?".

## Official documentation

- [The Python Tutorial, 5.1.3. List comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [The Python Tutorial, 4.9.6. Lambda expressions](https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions)
- [Sorting techniques: key functions](https://docs.python.org/3/howto/sorting.html#key-functions)
- [Built-in functions: `any`](https://docs.python.org/3/library/functions.html#any),
  [`all`](https://docs.python.org/3/library/functions.html#all),
  [`map`](https://docs.python.org/3/library/functions.html#map),
  [`filter`](https://docs.python.org/3/library/functions.html#filter)
- [Glossary: generator expression](https://docs.python.org/3/glossary.html#term-generator-expression)

[Course index](../../README.md) · Previous: [Lecture 15](../15-recursion/README.md) ·
Next: [Lecture 17 · Errors and exceptions](../17-errors-and-exceptions/README.md)
