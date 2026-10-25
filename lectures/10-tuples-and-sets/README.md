# Lecture 10 · Tuples and sets

## In this lecture you will learn

- **tuples**: fixed sequences that cannot change, and why that is useful;
- **packing and unpacking**: `x, y = point`, swapping, returning several values;
- **sets**: collections of unique items, with very fast membership tests;
- set operations (union, intersection, difference) and how to picture them;
- how to choose between a list, a tuple and a set.

## 1. Tuples: sequences that cannot change

A tuple is written with round brackets (or just commas):

```python
point = (3, 4)
date = (2026, 10, 25)
student = ("Thandi", 21, "Computer Science")
```

Indexing, slicing, `len`, `in` and loops work exactly as with lists. The difference: a tuple is
**immutable**. Once made, its items cannot be replaced, added or removed:

```python
point[0] = 5  # TypeError: 'tuple' object does not support item assignment
```

Why would you want a sequence you cannot change?

- **Safety.** Some data should not change once created: a date, a GPS coordinate, the RGB values of a
  colour. A tuple guarantees nobody changes it by accident (remember aliasing in lecture 9).
- **Meaning.** A list usually means "many things of the same kind" (`marks`); a tuple often means "one
  thing made of several parts" (a record): `(name, age, course)`. The position tells you what each
  part is.
- **Dictionary keys and set items** must not change, so tuples can be used there and lists cannot
  (lecture 11).

Beware the one-item tuple: `(5)` is just the number 5 in brackets; `(5,)` is a tuple. The comma makes
the tuple, not the brackets.

## 2. Packing and unpacking

**Packing**: several values separated by commas become one tuple: `point = 3, 4`.

**Unpacking**: a tuple (or list) on the right, several names on the left. Each name is tied to one
item, in order:

```python
x, y = point  # x = 3, y = 4
name, age, course = student
year, month, day = (2026, 10, 25)
```

```text
   name,      age,   course    =   ("Thandi",   21,   "Computer Science")
    │          │       │              │          │          │
    └──────────┼───────┼──────────────┘          │          │
               └───────┼─────────────────────────┘          │
                       └────────────────────────────────────┘
```

The number of names must match the number of items (otherwise `ValueError: too many values to
unpack`), unless you collect the rest with a star: `first, *rest = [1, 2, 3, 4]` gives `first = 1`,
`rest = [2, 3, 4]`.

Uses you will meet everywhere:

```python
a, b = b, a  # swap: the right side is packed first, then unpacked
for name, mark in zip(names, marks):
    ...  # unpacking in a loop (lecture 8)
for i, item in enumerate(items):
    ...
lowest, highest = min(marks), max(marks)
q, r = divmod(17, 5)  # a function that returns two values: q = 3, r = 2
```

## 3. Sets: unique items, fast membership

A set is an **unordered** collection of **unique** items, written with curly brackets:

```python
languages = {"python", "java", "python", "c"}
print(languages)  # {'c', 'java', 'python'}   (duplicates removed; order not guaranteed)
```

- Duplicates disappear automatically: `set([3, 1, 3, 2, 1])` → `{1, 2, 3}`. This is the quickest way to
  find the distinct values in a list.
- Sets have **no order and no index**: `languages[0]` is an error.
- `add(x)`, `remove(x)` (error if absent), `discard(x)` (no error), `x in s`, `len(s)`.
- An empty set is `set()`; `{}` is an empty **dictionary** (lecture 11).

### Why membership is fast

To answer `x in some_list`, Python compares `x` with the items **one by one** until it finds it: the
longer the list, the longer it takes. A set uses a technique called **hashing**: from the value itself,
it computes where in memory that value would be stored, and looks only there. `x in some_set` takes
about the same time whether the set holds ten items or ten million. (`examples/membership_speed.py`
measures the difference.) This is also why set items must be immutable: if an item changed, it would be
stored in the wrong place.

## 4. Set operations

Sets support the operations from mathematics. With the students in two courses:

```python
python_students = {"Amara", "Ben", "Chen", "Dineo"}
data_students = {"Chen", "Dineo", "Erik"}
```

```text
        python_students                data_students
      ┌────────────────────────┬──────────────────┐
      │   Amara      Ben       │  Chen    Dineo   │       Erik
      │                        │                  │
      └────────────────────────┴──────────────────┘
       only Python (difference)   both (intersection)   only Data
```

| Operation | Operator | Method | Result |
|---|---|---|---|
| in either (union) | `a \| b` | `a.union(b)` | `{"Amara", "Ben", "Chen", "Dineo", "Erik"}` |
| in both (intersection) | `a & b` | `a.intersection(b)` | `{"Chen", "Dineo"}` |
| in `a` but not `b` (difference) | `a - b` | `a.difference(b)` | `{"Amara", "Ben"}` |
| in exactly one (symmetric difference) | `a ^ b` | `a.symmetric_difference(b)` | `{"Amara", "Ben", "Erik"}` |
| is every item of `a` also in `b`? | `a <= b` | `a.issubset(b)` | `False` |

Real uses: friends you have in common, products in stock and ordered, permissions a user has and a
page needs, words in one document but not another.

## 5. Choosing a collection

| | list | tuple | set |
|---|---|---|---|
| Ordered (has positions)? | yes | yes | no |
| Can change? | yes | no | yes (add/remove) |
| Duplicates? | allowed | allowed | removed |
| `x in c` speed | slow for long lists | slow for long tuples | fast |
| Typical use | many items of one kind that change: a to-do list | a fixed record: a date, a coordinate | unique items, membership tests, comparisons |

## Examples

- [`examples/tuples_and_unpacking.py`](examples/tuples_and_unpacking.py): records, immutability,
  unpacking, star unpacking, swapping and `divmod`.
- [`examples/set_operations.py`](examples/set_operations.py): removing duplicates and every set
  operation on two course enrolment lists.
- [`examples/membership_speed.py`](examples/membership_speed.py): measures `x in list` against
  `x in set` for growing sizes.

## How to think about it

- **Ask what the collection means.** "Many of the same kind, changing" → list. "One thing with fixed
  parts" → tuple. "Which ones are present?" → set.
- **Reach for a set when you hear "unique", "distinct", "in common", "already seen" or "is it allowed?"**
- **Unpack instead of indexing**: `name, age = record` is clearer than `record[0]`, `record[1]`.

## Common mistakes

- `(5)` instead of `(5,)` for a one-item tuple.
- `{}` for an empty set (it is an empty dict; use `set()`).
- Expecting a set to keep the order you added things in.
- Putting a list inside a set: `TypeError: unhashable type: 'list'` (use a tuple).

## Exercises

1. **Rotate three.** With one line of unpacking, turn `a, b, c = 1, 2, 3` into `a = 2, b = 3, c = 1`.
2. **Min and max together.** Write code that goes through `[23, 7, 42, 15]` once and produces the tuple
   `(lowest, highest)`, then unpack it.
3. **Mutual friends.** Given two people's friend lists, print the friends they share, sorted, and the
   friends only the first person has.
4. **Vocabulary.** Count the distinct words (ignore case) in `"the cat and the hat and the bat"`.
5. **Duplicates?** Using a set, check whether a list contains any duplicate, in one line.
6. **Choose.** List, tuple or set? (a) the RGB colour (255, 128, 0); (b) the IDs of students who have
   submitted; (c) the songs in a playlist; (d) a latitude/longitude pair; (e) the tags on a blog post.

Solutions: [`solutions.py`](solutions.py)

## Summary

- Tuples are immutable sequences; use them for fixed records and as dict keys.
- Unpacking: `a, b = b, a`; `first, *rest = items`; unpack in `for` loops.
- Sets hold unique items, are unordered, and test membership very fast thanks to hashing.
- `|` union, `&` intersection, `-` difference, `^` symmetric difference.

## Official documentation

- [The Python Tutorial, 5.3. Tuples and sequences](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)
- [The Python Tutorial, 5.4. Sets](https://docs.python.org/3/tutorial/datastructures.html#sets)
- [Set types: `set`, `frozenset`](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)
- [Glossary: hashable](https://docs.python.org/3/glossary.html#term-hashable)

[Course index](../../README.md) · Previous: [Lecture 9](../09-lists/README.md) ·
Next: [Lecture 11 · Dictionaries](../11-dictionaries/README.md)
