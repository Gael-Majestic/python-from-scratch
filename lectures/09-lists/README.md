# Lecture 9 · Lists

## In this lecture you will learn

- how a **list** stores many values in order, and how to read and change them;
- the most useful list methods, and `sort()` versus `sorted()`;
- **mutability**: why changing a list through one name changes it for every name tied to it;
- how to **copy** a list properly;
- lists of lists (grids and tables), and the pitfalls of building them.

## 1. A list holds values in order

```python
marks = [67, 82, 45, 91]
```

```text
 marks ──►  ┌────┬────┬────┬────┐
            │ 67 │ 82 │ 45 │ 91 │
            └────┴────┴────┴────┘
 index:       0    1    2    3        (and -4 -3 -2 -1 from the end)
```

Lists use the same indexing and slicing as strings (lecture 4): `marks[0]` is 67, `marks[-1]` is 91,
`marks[1:3]` is `[82, 45]`, `len(marks)` is 4. A list can hold any values, even of mixed types, but in
practice a list usually holds many values **of the same kind**: marks, names, prices, rows.

## 2. Lists can be changed (mutable)

Unlike strings, lists can be changed **in place**:

```python
marks[2] = 50  # replace an item         [67, 82, 50, 91]
marks.append(74)  # add at the end          [67, 82, 50, 91, 74]
marks.insert(0, 100)  # add at a position       [100, 67, 82, 50, 91, 74]
marks.remove(82)  # remove the first 82     [100, 67, 50, 91, 74]
last = marks.pop()  # remove and return the last item   last = 74
del marks[0]  # remove by position      [67, 50, 91]
```

| Method / operation | Does |
|---|---|
| `lst.append(x)` | add `x` at the end |
| `lst.extend(other)` or `lst += other` | add all items of `other` |
| `lst.insert(i, x)` | insert `x` before position `i` |
| `lst.remove(x)` | remove the first `x` (ValueError if absent) |
| `lst.pop()` / `lst.pop(i)` | remove and return the last item / item `i` |
| `x in lst` | is `x` in the list? |
| `lst.index(x)`, `lst.count(x)` | position of the first `x`; how many times `x` occurs |
| `lst.sort()` | sort **in place**, returns `None` |
| `sorted(lst)` | return a **new** sorted list, `lst` unchanged |
| `lst.reverse()`, `reversed(lst)` | in place / a reversed view |
| `min(lst)`, `max(lst)`, `sum(lst)`, `len(lst)` | built-in helpers |

`sort()` versus `sorted()`: `lst.sort()` changes the list and returns `None`, so
`marks = marks.sort()` throws your list away and leaves `marks = None`. Use `marks.sort()` alone, or
`new = sorted(marks)`.

## 3. Two names, one list (aliasing)

This is the most important idea in the lecture. Remember from lecture 2 that a variable is a **name
tied to a value**. Assignment never copies:

```python
a = [1, 2, 3]
b = a  # b is tied to the SAME list
b.append(4)
print(a)  # [1, 2, 3, 4]   ← a changed too!
```

```text
 after b = a:                     after b.append(4):

  a ──►┌───┬───┬───┐               a ──►┌───┬───┬───┬───┐
       │ 1 │ 2 │ 3 │                    │ 1 │ 2 │ 3 │ 4 │
  b ──►└───┴───┴───┘               b ──►└───┴───┴───┴───┘
       one list, two names              still one list, changed through b
```

There is only one list; `a` and `b` are two labels on it. Changing the list through either name changes
it for both. With numbers and strings you never noticed this because they cannot be changed in place:
`b = b + 1` makes a *new* number and re-ties `b`. Lists are **mutable**, so `b.append(4)` changes the
one shared list.

The same happens when you pass a list to a function (lecture 12): the function receives the same list,
not a copy.

### Making a real copy

```python
b = a.copy()  # or a[:]  or list(a)
b.append(4)
print(a)  # [1, 2, 3]      ← a is unchanged
```

```text
  a ──►┌───┬───┬───┐       b ──►┌───┬───┬───┬───┐
       │ 1 │ 2 │ 3 │            │ 1 │ 2 │ 3 │ 4 │
       └───┴───┴───┘            └───┴───┴───┴───┘     two separate lists
```

`a == b` asks "same contents?"; `a is b` asks "same object?". After `b = a`, both are `True`; after
`b = a.copy()`, `a == b` is `True` but `a is b` is `False`.

## 4. Lists of lists

A list can contain lists: a table or a grid.

```python
board = [
    ["X", "O", " "],
    [" ", "X", " "],
    ["O", " ", "X"],
]
board[1][2]  # row 1, column 2  →  " "
board[0][1] = "O"  # change one cell
```

```text
              col 0  col 1  col 2
 board[0] → [  "X",   "O",   " " ]
 board[1] → [  " ",   "X",   " " ]
 board[2] → [  "O",   " ",   "X" ]
```

**Pitfall:** `grid = [[0] * 3] * 3` looks like a 3×3 grid but contains the **same row three times**
(three labels on one list). Setting `grid[0][0] = 1` changes the first cell of every row. Build each
row separately instead: `grid = [[0] * 3 for _ in range(3)]` (comprehensions are lecture 16) or with a
loop that appends a new row each time.

`copy()` is a **shallow** copy: for a list of lists, it copies the outer list, but the rows are still
shared. `copy.deepcopy(grid)` copies everything, rows included.

## 5. Looping over lists

```python
for mark in marks:  # read each item
    print(mark)

for i in range(len(marks)):  # when you need to change items by position
    marks[i] = marks[i] + 5

for i, mark in enumerate(marks):  # position and item together
    print(i, mark)
```

Do not add or remove items from a list **while looping over it**: the loop's position gets out of step
and items are skipped. Loop over a copy (`for x in marks[:]`) or build a new list.

## Examples

- [`examples/aliasing_and_copies.py`](examples/aliasing_and_copies.py): two names on one list, real
  copies, `==` versus `is`, and the shallow-copy trap.
- [`examples/shopping_list.py`](examples/shopping_list.py): every common list method on a shopping list,
  and `sort()` versus `sorted()`.
- [`examples/grids.py`](examples/grids.py): a tic-tac-toe board, checking rows and diagonals, and the
  `[[0] * 3] * 3` trap.

## How to think about it

- **Draw the boxes and the arrows.** For any code with lists, draw each list once and an arrow for each
  name. Ask "how many lists are there?" before "what is in them?".
- **Does this operation change the list, or make a new one?** `append`, `sort`, `remove`, `marks[0] = ...`
  change it; `+`, slicing, `sorted()` make new ones. Methods that change a list return `None`.
- **Copy when you need independence**, especially before modifying a list someone else gave you.

## Common mistakes

- `marks = marks.sort()` (now `marks` is `None`).
- Expecting `b = a` to copy.
- `[[0] * 3] * 3` for a grid.
- Removing items while looping over the same list.
- `marks[len(marks)]`: the last valid index is `len(marks) - 1`.

## Exercises

1. **Unique.** Remove duplicates from `[3, 1, 3, 2, 1, 5]`, keeping the first occurrence of each
   (`[3, 1, 2, 5]`).
2. **Second largest.** Find the second largest **distinct** value in `[7, 3, 9, 9, 4]` with one loop.
3. **Rotate.** Rotate a list to the right by `k` positions: `[1, 2, 3, 4, 5]`, `k = 2` → `[4, 5, 1, 2, 3]`.
4. **Merge.** Merge two **sorted** lists into one sorted list with a single loop (no `sort`).
5. **Transpose.** Turn the rows of a 2×3 table into the rows of a 3×2 table.
6. **Explain the bug.** Why does this print `[1, 2, 99]` twice?
   `original = [1, 2, 3]` / `backup = original` / `original[2] = 99` / `print(original, backup)`. Fix it.

Solutions: [`solutions.py`](solutions.py)

## Summary

- A list is an ordered, changeable collection: index, slice, `append`, `insert`, `remove`, `pop`.
- `sort()` changes the list and returns `None`; `sorted()` returns a new list.
- Assignment ties another name to the **same** list; changes are visible through every name.
- Copy with `.copy()`, `[:]` or `list()`; use `copy.deepcopy` for lists of lists.
- Build grids row by row, never with `[[0] * n] * n`.

## Official documentation

- [The Python Tutorial, 3.1.3. Lists](https://docs.python.org/3/tutorial/introduction.html#lists)
- [The Python Tutorial, 5.1. More on lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
- [Programming FAQ: why did changing list 'y' also change list 'x'?](https://docs.python.org/3/faq/programming.html#why-did-changing-list-y-also-change-list-x)
- [`copy`: shallow and deep copy operations](https://docs.python.org/3/library/copy.html)

[Course index](../../README.md) · Previous: [Lecture 8](../08-for-loops-and-range/README.md) ·
Next: [Lecture 10 · Tuples and sets](../10-tuples-and-sets/README.md)
