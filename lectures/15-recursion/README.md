# Lecture 15 · Recursion

## In this lecture you will learn

- what it means for a function to **call itself**, and why that is not an infinite loop;
- the two parts of every recursive function: the **base case** and the **recursive case**;
- what happens on the **call stack** during recursion, step by step;
- why naive recursion can be very slow, and how **memoisation** fixes it;
- where recursion is the natural tool: **nested structures** like folders, menus and JSON.

## 1. A function that calls itself

Imagine a set of Russian dolls. To count them: open the outer doll; if there is nothing inside, that is
1 doll; otherwise it is 1 plus the number of dolls inside. "The number of dolls inside" is **the same
question, on a smaller set**. That is recursion: solving a problem by solving a smaller version of the
same problem.

```python
def countdown(n):
    if n == 0:  # base case: the smallest problem, answered directly
        print("Lift off!")
        return
    print(n)
    countdown(n - 1)  # recursive case: the same problem, one step smaller
```

Every recursive function needs:

1. a **base case** that is answered **without** recursion (here `n == 0`), and
2. a **recursive case** that calls the function on a **smaller** input, so that it eventually reaches the
   base case.

Miss either one and the calls never stop. Python gives up after about 1,000 nested calls with
`RecursionError: maximum recursion depth exceeded`.

## 2. Factorial, and the call stack

n! ("n factorial") = n × (n − 1) × ... × 1, and 0! = 1. Notice that n! = n × (n − 1)!: the problem
contains a smaller copy of itself.

```python
def factorial(n):
    if n == 0:
        return 1  # base case
    return n * factorial(n - 1)  # recursive case
```

What happens when we call `factorial(4)`? Each call **waits** for the call it made, so the calls pile up on
the call stack (lecture 13), then **unwind** as each one returns:

```text
 factorial(4) = 4 * factorial(3)                          going down: each call waits
                    factorial(3) = 3 * factorial(2)
                                       factorial(2) = 2 * factorial(1)
                                                          factorial(1) = 1 * factorial(0)
                                                                             factorial(0) = 1   ← base case
                                                          factorial(1) = 1 * 1 = 1            coming back up
                                       factorial(2) = 2 * 1 = 2
                    factorial(3) = 3 * 2 = 6
 factorial(4) = 4 * 6 = 24
```

Five calls are active at the deepest point, each with **its own `n`** in its own frame. That is why
recursion works: every call has its own room (lecture 13), so the `n` of one call is not overwritten by
the next.

**How to read recursive code:** trust that the recursive call works for the smaller input (just as you
trust `len` works), and only check two things: is the base case right, and does the recursive case
correctly build the answer from the smaller answer? This "leap of faith" is the key to writing
recursion, not tracing every call.

## 3. When recursion is slow: Fibonacci

The Fibonacci numbers are 0, 1, 1, 2, 3, 5, 8, 13, ...: each is the sum of the two before it.

```python
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

Correct, but look at the calls for `fib(5)`:

```text
                          fib(5)
                 ┌──────────┴──────────┐
              fib(4)                 fib(3)
           ┌────┴────┐             ┌───┴───┐
        fib(3)     fib(2)        fib(2)  fib(1)
       ┌──┴──┐     ┌─┴─┐         ┌─┴─┐
    fib(2) fib(1) fib(1) fib(0) fib(1) fib(0)
    ┌─┴─┐
 fib(1) fib(0)
```

`fib(3)` is computed twice, `fib(2)` three times... The number of calls roughly doubles with each step:
`fib(30)` makes about 2.7 million calls. **Memoisation** fixes this: remember every answer the first time,
and look it up afterwards:

```python
from functools import lru_cache


@lru_cache(maxsize=None)  # a decorator (lecture 24): stores the result of every call
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

Now each `fib(k)` is computed once: `fib(30)` needs 31 computations instead of 2.7 million calls.

## 4. Where recursion shines: nested structures

Some data is nested to an unknown depth: folders inside folders, comments with replies to replies, a
menu with sub-menus, JSON documents. A loop handles one level; recursion handles any depth, because the
structure itself is recursive ("a folder contains files and **folders**").

```python
folder = {
    "notes.txt": 120,
    "photos": {"cat.jpg": 3400, "holiday": {"beach.jpg": 5100, "sea.jpg": 4800}},
    "cv.pdf": 900,
}


def total_size(folder):
    total = 0
    for name, content in folder.items():
        if isinstance(content, dict):  # a sub-folder: the same problem, smaller
            total += total_size(content)
        else:  # a file: its size (the base case)
            total += content
    return total
```

## 5. Recursion or a loop?

Anything recursive can be written with a loop (and a stack), and the reverse. Guidelines:

- **Loop** for straightforward repetition (sum a list, count down): simpler and no depth limit.
- **Recursion** when the problem or the data is naturally recursive: trees, nested structures,
  divide-and-conquer algorithms (binary search, merge sort), exploring choices (puzzles, mazes).
- Python's recursion depth is limited (about 1,000) and each call has a cost, so avoid recursion over
  very long sequences.

## Examples

- [`examples/factorial_stack.py`](examples/factorial_stack.py): factorial printing each call going down
  and each return coming back up.
- [`examples/fibonacci_memo.py`](examples/fibonacci_memo.py): counts the calls of naive Fibonacci versus
  memoised Fibonacci.
- [`examples/nested_structures.py`](examples/nested_structures.py): total size of a folder tree, the
  deepest level, flattening nested lists, and a missing base case.

## How to think about it

- **Find the smaller version of the problem**: "the sum of a list is the first item plus the sum of the
  rest"; "the size of a folder is the sizes of its files plus the sizes of its sub-folders".
- **Write the base case first**: the smallest input you can answer immediately (empty list, 0, a file).
- **Take the leap of faith**: assume the recursive call returns the right answer for the smaller input,
  and use it.

## Common mistakes

- No base case, or a base case that is never reached (`n - 1` when `n` starts negative):
  `RecursionError`.
- A recursive call on an input that is not smaller.
- Forgetting to **return** the recursive result: `factorial(n - 1)` without `return n * ...` returns
  `None`.
- Naive recursion with repeated sub-problems (Fibonacci) on large inputs.

## Exercises

1. **Sum of digits** of a non-negative integer, recursively (`sum_digits(4732)` → 16).
2. **Reverse a string** recursively (the reverse of `s` is the reverse of `s[1:]` followed by `s[0]`).
3. **Power.** `power(b, e)` for whole `e ≥ 0`, using `bᵉ = (b^(e/2))²` when `e` is even, so that
   `power(2, 1000)` needs only about 10 multiplications.
4. **Count in a nested list.** `count(nested, x)` counts how often `x` appears in a list that may contain
   lists, to any depth.
5. **Palindrome** recursively: a word is a palindrome if its first and last letters are equal and the middle
   is a palindrome.
6. **Explain and fix.** `def total(items): return items[0] + total(items[1:])` crashes. With what error,
   and why? Fix it.

Solutions: [`solutions.py`](solutions.py)

## Summary

- A recursive function calls itself on a smaller input until it reaches a base case.
- Each call has its own frame; calls pile up on the stack, then unwind as they return.
- Trust the recursive call; check the base case and how the answer is built.
- Repeated sub-problems make naive recursion exponential; memoise with `functools.lru_cache`.
- Use recursion for naturally recursive data (trees, nested structures); loops for simple repetition.

## Official documentation

- [The Python Tutorial, 4.8. Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
  (with a recursive example)
- [`functools.lru_cache` and `functools.cache`](https://docs.python.org/3/library/functools.html#functools.lru_cache)
- [`sys.getrecursionlimit`](https://docs.python.org/3/library/sys.html#sys.getrecursionlimit)
- [Built-in functions: `isinstance`](https://docs.python.org/3/library/functions.html#isinstance)

[Course index](../../README.md) · Previous: [Lecture 14](../14-problem-solving-and-algorithms/README.md) ·
Next: [Lecture 16 · Comprehensions and functional tools](../16-comprehensions-and-functional-tools/README.md)
