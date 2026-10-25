# Lecture 14 · Problem solving and algorithms

## In this lecture you will learn

- a step-by-step **method** for going from a problem description to working code;
- how to write **pseudocode** and **test cases** before writing Python;
- **debugging** strategies that work when you are stuck;
- what an **algorithm** is, with searching and sorting as examples;
- how to compare algorithms by **counting steps** (an introduction to "Big-O").

## 1. Programming is problem solving

Knowing the syntax is like knowing the words of a language; it does not make you a writer. The hard
part of programming is turning a vague problem into precise steps. The mathematician George Pólya
described a method for solving problems that fits programming perfectly:

```mermaid
flowchart LR
    U["1. Understand<br/>restate it, examples"] --> P["2. Plan<br/>pseudocode"]
    P --> C["3. Code<br/>small steps"]
    C --> T["4. Test<br/>examples, edge cases"]
    T --> R["5. Review<br/>simplify, improve"]
    T -- fails --> P
```

### 1. Understand the problem

- **Restate it in your own words.** "Given a list of marks, report how many students passed."
- **Identify inputs and outputs**, with their types: input: a list of numbers; output: one integer.
- **Work examples by hand**, including unusual ones: `[67, 45, 82]` → 2; `[]` → 0; `[50]` → 1 (is 50 a
  pass?). If you cannot solve an example by hand, you cannot program it. Unusual inputs (empty, one item,
  boundaries, negative numbers) are called **edge cases**.

### 2. Plan in pseudocode

**Pseudocode** is the algorithm in plain, structured language, without worrying about syntax:

```text
count = 0
for each mark in the list:
    if the mark is at least 50:
        add 1 to count
answer is count
```

If the pseudocode is right, translating it to Python is easy. If you cannot write the pseudocode, more
Python syntax will not help; go back to step 1.

### 3. Code it, in small steps

Translate one line of pseudocode at a time, running the program as you go.

### 4. Test it

Run it on the examples from step 1, **especially the edge cases**. Write them as `assert` lines so that
they are checked every time (lecture 25 turns this into proper tests):

```python
assert count_passed([67, 45, 82]) == 2
assert count_passed([]) == 0
assert count_passed([50]) == 1
```

### 5. Review

Is there a simpler way? A clearer name? Repeated code that should be a function? Does it work for a list
of a million marks?

## 2. When it does not work: debugging

A bug is a difference between what you **think** the code does and what it **actually** does. Debugging is
finding where those two first differ.

1. **Read the error message** (lecture 1): the last line says what, the line number says where.
2. **Reproduce it with the smallest input** that still fails.
3. **Print the state.** Add `print(f"{i=} {total=}")` inside the loop (the `=` shows the name and the
   value) and compare each value with what you expected. The first surprising value points to the bug.
4. **Trace it on paper** with a trace table (lecture 2).
5. **Explain the code line by line, out loud**, to a friend or to a rubber duck. Saying "and then this
   line adds one to..." often reveals that it does not. (This is a real technique, called *rubber duck
   debugging*.)
6. **Divide and conquer.** If a long program fails, check the value halfway through. Wrong already? The bug
   is in the first half; fine? It is in the second. Repeat.
7. **Take a break.** Fresh eyes find in two minutes what tired eyes missed for an hour.

## 3. Algorithms

An **algorithm** is a precise, finite list of steps that solves a problem. You already know some: the
loop patterns of lecture 8 are algorithms, and so is guessing a number by halving (lecture 7). Two classic
families are worth knowing by heart.

### Searching

**Linear search**: look at each item in turn until you find the target.

```text
find 37 in [12, 5, 37, 8, 41]:   12? no   5? no   37? yes → found at index 2 (3 comparisons)
```

It works on any list, but in the worst case it checks **every** item.

**Binary search**: on a **sorted** list, look at the middle item. If the target is smaller, it can only be
in the left half; if larger, in the right half. Each comparison throws away half of what is left.

```text
find 37 in [5, 8, 12, 19, 23, 31, 37, 41, 56, 60]
 step 1:  [5  8  12  19  23  31  37  41  56  60]   middle 23 < 37 → keep the right half
 step 2:                    [31  37  41  56  60]   middle 41 > 37 → keep the left half
 step 3:                    [31  37]               middle 31 < 37 → keep the right half
 step 4:                        [37]               found (4 comparisons)
```

For a million sorted items, binary search needs at most **20** comparisons; linear search may need a
million. That is the power of a better algorithm.

### Sorting

**Selection sort**: find the smallest item and swap it to the front; then the smallest of the rest into
second place; and so on.

```text
[29, 10, 14, 37, 13]
 pass 1: smallest is 10 → swap with 29    [10 | 29, 14, 37, 13]
 pass 2: smallest of the rest is 13       [10, 13 | 14, 37, 29]
 pass 3: 14 is already in place           [10, 13, 14 | 37, 29]
 pass 4: 29 ↔ 37                          [10, 13, 14, 29 | 37]   sorted
```

Simple to understand, but for n items it makes about n²/2 comparisons. Python's built-in `sorted()` uses a
far cleverer algorithm (Timsort) that needs roughly n × log₂(n). In real programs, **use `sorted()`**; write
selection sort once to understand what sorting involves.

## 4. Counting steps: how algorithms grow

We compare algorithms by how the number of steps **grows** when the input grows:

| Steps for n items | Name | Example | n = 10 | n = 1,000 | n = 1,000,000 |
|---|---|---|---|---|---|
| constant | O(1) | look up a key in a dict, `x in a_set` | 1 | 1 | 1 |
| log₂ n | O(log n) | binary search | 4 | 10 | 20 |
| n | O(n) | linear search, sum of a list | 10 | 1,000 | 1,000,000 |
| n log₂ n | O(n log n) | `sorted()` | 33 | 10,000 | 20,000,000 |
| n² | O(n²) | selection sort, comparing every pair | 100 | 1,000,000 | 10¹² |

The **Big-O** notation keeps only the part that dominates for large n. You do not need the mathematics yet;
just develop the habit of asking "**what happens to my loop when the list is 1,000 times bigger?**". Two
nested loops over the same list (O(n²)) are fine for 100 items and hopeless for 1,000,000.

## Examples

- [`examples/searching.py`](examples/searching.py): linear and binary search, counting comparisons for
  growing lists.
- [`examples/selection_sort.py`](examples/selection_sort.py): selection sort printing each pass, and a
  comparison count against the n²/2 estimate.
- [`examples/two_sum.py`](examples/two_sum.py): one problem solved with the full method, first with
  nested loops (O(n²)) then with a set (O(n)), and timed.

## How to think about it

- **Never start by typing code.** Start with examples you solve by hand, then pseudocode.
- **Edge cases are where bugs live**: empty input, one item, all items equal, the boundaries of every
  condition.
- **A wrong assumption is the usual bug.** When stuck, list what you assume is true at the failing line,
  and check each with a `print`.

## Common mistakes

- Coding before understanding: the program solves a different problem.
- Testing only the "normal" example.
- Changing many things at once while debugging (you will not know which change mattered).
- Using binary search on an unsorted list.

## Exercises

1. **Method.** Write examples, pseudocode, then code for `count_long_words(text, n)`: how many words are
   longer than `n` letters.
2. **Is it sorted?** `is_sorted(items)` returns `True` if every item is ≤ the next one, in one loop. Test it
   on `[]`, `[5]`, `[1, 2, 2, 3]` and `[3, 1]`.
3. **Binary search.** Implement `binary_search(items, target)` returning the index or `-1`, and test it on
   every item of a sorted list and on missing values.
4. **Duplicates, fast.** Write `has_duplicate(items)` in O(n) using a set of "seen" items, returning as soon
   as a duplicate appears.
5. **Debug.** This function should return the average of the positive numbers but is wrong. Find the bugs
   with the debugging steps, then fix it: `total = 0; count = 0; for n in numbers: if n > 0: total += n;
   count = 1; return total / len(numbers)`.
6. **Count the steps.** How many times does the inner line run for `n = 100`?
   `for i in range(n): for j in range(i): steps += 1`.

Solutions: [`solutions.py`](solutions.py)

## Summary

- Method: understand (examples, edge cases) → plan (pseudocode) → code (small steps) → test → review.
- Debugging: read the error, shrink the input, print the state, trace, explain aloud, divide and conquer.
- Linear search checks items one by one; binary search halves a sorted list each step.
- Selection sort is O(n²); `sorted()` is O(n log n): use `sorted()`.
- Ask how the work grows when the input grows.

## Official documentation and further reading

- [Sorting techniques (HOWTO)](https://docs.python.org/3/howto/sorting.html)
- [`bisect`: binary search in the standard library](https://docs.python.org/3/library/bisect.html)
- [Time complexity of Python operations (Python wiki)](https://wiki.python.org/moin/TimeComplexity)
- Pólya, G. 1945. *How to Solve It*. Princeton University Press (the four-step method).

[Course index](../../README.md) · Previous: [Lecture 13](../13-scope-and-arguments/README.md) ·
Next: [Lecture 15 · Recursion](../15-recursion/README.md)
