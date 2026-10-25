# Lecture 8 · `for` loops and `range`

## In this lecture you will learn

- how `for` visits **each item of a sequence** in turn;
- `range()` for counting, with a picture of what it produces;
- when to choose `for` and when `while`;
- the loop patterns you will use every day: total, count, maximum, search, and `for ... else`;
- `enumerate`, `zip`, and **nested loops**.

## 1. `for` visits each item

```python
for letter in "CAT":
    print(letter)
```

```text
 "CAT"   →   round 1: letter = "C"   → print C
             round 2: letter = "A"   → print A
             round 3: letter = "T"   → print T
             no items left           → the loop ends
```

`for name in sequence:` takes the items of the sequence **one at a time**, ties the **loop variable**
(`letter`) to the current item, and runs the block. You do not create, test or update a counter: the
loop ends by itself when there are no items left, so a `for` loop cannot accidentally run forever.

Strings, lists, `range`, files, dictionaries: anything you can loop over is called an **iterable**.

## 2. `range`: counting

`range(stop)` produces the whole numbers from 0 **up to but not including** `stop` (the same rule as
slicing):

```text
range(5)          0  1  2  3  4                 (5 numbers, starting at 0)
range(2, 6)             2  3  4  5              (start at 2, stop before 6)
range(0, 10, 3)   0        3        6        9  (step 3)
range(5, 0, -1)   5  4  3  2  1                 (counting down; stops before 0)
```

```python
for i in range(1, 6):
    print(i, "x 7 =", i * 7)
```

`range` does not build a list of numbers in memory; it produces them one by one as the loop asks, so
`range(1_000_000_000)` costs nothing until you use it.

## 3. `for` or `while`?

| Use `for` when... | Use `while` when... |
|---|---|
| you loop over a collection, or a known number of times | you repeat until something happens |
| "for each student", "10 times", "each line of the file" | "until the user types quit", "until the balance doubles" |

If you write `while i < len(items):` with `i += 1` at the end, you probably want a `for` loop.

## 4. Everyday loop patterns

**Total and count**:

```python
marks = [67, 82, 45, 91, 58]
total = 0
passed = 0
for mark in marks:
    total += mark
    if mark >= 50:
        passed += 1
average = total / len(marks)  # 68.6, and 4 students passed
```

**Maximum** (the "best so far" pattern): start with the first item, replace it whenever you see
something better.

```python
best = marks[0]
for mark in marks:
    if mark > best:
        best = mark  # 91
```

**Search**: stop as soon as you find what you are looking for. Python's `for ... else` runs the `else`
block **only if the loop finished without `break`**, which is exactly "not found":

```python
for mark in marks:
    if mark < 50:
        print("Someone failed:", mark)
        break
else:
    print("Everyone passed")
```

## 5. `enumerate` and `zip`

`enumerate` gives you the position along with each item (no manual counter):

```python
for position, name in enumerate(["Amara", "Ben", "Chen"], start=1):
    print(position, name)  # 1 Amara / 2 Ben / 3 Chen
```

`zip` walks through two (or more) sequences side by side:

```python
names = ["Amara", "Ben", "Chen"]
marks = [82, 67, 91]
for name, mark in zip(names, marks):
    print(f"{name}: {mark}")
```

```text
 names:  "Amara"   "Ben"   "Chen"
           │         │        │
 marks:    82        67       91
         round 1   round 2  round 3
```

## 6. Nested loops

A loop inside a loop: for **each** round of the outer loop, the inner loop runs **completely**.

```python
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end="\t")
    print()  # new line after each row
```

```text
          col=1  col=2  col=3
 row=1      1      2      3      ← the inner loop ran 3 times
 row=2      2      4      6      ← and again 3 times
 row=3      3      6      9      ← and again: 3 x 3 = 9 rounds in total
```

Nested loops are how you go through grids, tables, pairs of items and images. Be aware that the work
multiplies: two nested loops over 1,000 items run a million times.

## Examples

- [`examples/range_explained.py`](examples/range_explained.py): many `range` calls next to the numbers
  they produce.
- [`examples/loop_patterns.py`](examples/loop_patterns.py): total, count, maximum, search with
  `for ... else`, `enumerate` and `zip` on a class list.
- [`examples/nested_loops.py`](examples/nested_loops.py): a multiplication table, a triangle of stars,
  and all pairs of a list.

## How to think about it

- **Name the loop variable for one item**: `for student in students`, `for line in lines`. Then the body
  reads like English.
- **Decide what the loop builds** before writing it: a total? a count? the best item? a new list? Create
  that variable **before** the loop and update it **inside**.
- **For nested loops, trace one full round of the outer loop** first; the rest repeats it.

## Common mistakes

- `range(1, 10)` stops at 9; use `range(1, 11)` to include 10.
- Changing the loop variable inside the loop (`i = i + 1` in a `for` loop) does not skip anything: the
  next round ties `i` to the next item anyway.
- Putting the "result" line inside the loop (prints the running total every round) or the update line
  outside (counts only the last item). Check the indentation.
- Modifying a list while looping over it: loop over a copy instead (lecture 9).

## Exercises

1. **FizzBuzz.** For 1 to 30, print `Fizz` for multiples of 3, `Buzz` for multiples of 5, `FizzBuzz` for
   multiples of both, otherwise the number.
2. **Factorial.** Compute 10! = 1 × 2 × ... × 10 with a `for` loop.
3. **Vowels.** Count the vowels in `"Programming in Python is fun"`.
4. **Pyramid.** Print a centred pyramid of `*` with 5 rows (1, 3, 5, 7, 9 stars).
5. **Primes.** Print all prime numbers below 50, using a nested loop and `for ... else`.
6. **Ranking.** Given `names` and `marks`, print a numbered report (`1. Chen 91`) from the highest mark
   to the lowest (hint: `sorted(zip(marks, names), reverse=True)`).

Solutions: [`solutions.py`](solutions.py)

## Summary

- `for item in iterable:` runs the block once per item; it ends by itself.
- `range(start, stop, step)` counts, excluding `stop`.
- Patterns: total, count, best-so-far, search with `break` and `for ... else`.
- `enumerate` adds positions; `zip` pairs sequences.
- Nested loops: the inner loop runs completely for each outer round.

## Official documentation

- [The Python Tutorial, 4.2. `for` statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [The Python Tutorial, 4.3. The `range()` function](https://docs.python.org/3/tutorial/controlflow.html#the-range-function)
- [Built-in functions: `enumerate`](https://docs.python.org/3/library/functions.html#enumerate),
  [`zip`](https://docs.python.org/3/library/functions.html#zip)
- [The Python Tutorial, 5.6. Looping techniques](https://docs.python.org/3/tutorial/datastructures.html#looping-techniques)

[Course index](../../README.md) · Previous: [Lecture 7](../07-while-loops/README.md) ·
Next: [Lecture 9 · Lists](../09-lists/README.md)
