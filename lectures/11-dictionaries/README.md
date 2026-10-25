# Lecture 11 · Dictionaries

## In this lecture you will learn

- how a **dictionary** maps **keys** to **values**, like a phone book or a real dictionary;
- reading, adding, changing and removing entries, and avoiding `KeyError`;
- looping over keys, values and **items**;
- the two patterns you will use constantly: **counting** and **grouping**;
- **nested** data: lists of dictionaries and dictionaries of lists, the shape of JSON.

## 1. Looking things up by name, not by position

A list finds values by **position**: `marks[2]`. Often you want to find a value by a **name** instead:
the phone number of "Thandi", the price of "milk", the capital of "Kenya". A **dictionary** (`dict`)
stores **key → value** pairs:

```python
phone = {
    "Thandi": "082 555 0101",
    "Ben": "071 555 0199",
    "Chen": "060 555 0142",
}
phone["Ben"]  # '071 555 0199'
```

```text
        key                value
   ┌──────────┐      ┌────────────────┐
   │ "Thandi" │ ───► │ "082 555 0101" │
   │ "Ben"    │ ───► │ "071 555 0199" │
   │ "Chen"   │ ───► │ "060 555 0142" │
   └──────────┘      └────────────────┘
   keys are unique;   values can be anything
   you look up by key (and repeated)
```

Like sets (lecture 10), dictionaries use **hashing**, so looking up a key is fast however big the
dictionary is. And like sets, **keys must be immutable** (strings, numbers, tuples), while values can be
anything, including lists and other dictionaries. Since Python 3.7 a dictionary remembers the order in
which keys were added.

## 2. Reading, adding, changing, removing

```python
phone["Dineo"] = "083 555 0177"  # add a new key
phone["Ben"] = "072 555 0100"  # the key exists: replace its value
del phone["Chen"]  # remove a key (KeyError if absent)
number = phone.pop("Dineo")  # remove and return the value
"Thandi" in phone  # True: does the KEY exist?
len(phone)  # number of key-value pairs
```

Asking for a key that is not there raises `KeyError`:

```python
phone["Erik"]  # KeyError: 'Erik'
phone.get("Erik")  # None: no error
phone.get("Erik", "unknown")  # 'unknown': a default of your choice
```

Use `d[key]` when the key **must** be there (a missing key is a bug you want to hear about); use
`d.get(key, default)` when a missing key is normal.

## 3. Looping

```python
for name in phone:  # looping over a dict gives its KEYS
    print(name)

for number in phone.values():  # just the values
    print(number)

for name, number in phone.items():  # key and value together: the most useful form
    print(f"{name}: {number}")
```

`items()` gives `(key, value)` tuples, which we unpack in the `for` line (lecture 10).

## 4. Pattern: counting

How many times does each word appear? Use the word as the key and the count as the value:

```python
counts = {}
for word in "the cat and the hat and the bat".split():
    counts[word] = counts.get(word, 0) + 1
# {'the': 3, 'cat': 1, 'and': 2, 'hat': 1, 'bat': 1}
```

Read the line carefully: "the count so far (or 0 if this is the first time), plus one". This single
pattern answers a huge number of questions: votes per candidate, visits per page, errors per type.
(The standard library's `collections.Counter` does the same in one line; lecture 19.)

## 5. Pattern: grouping

Which students are in which course? The key is the group, the value is a **list** of members:

```python
enrolments = [("Amara", "Python"), ("Ben", "Data"), ("Chen", "Python")]
by_course = {}
for student, course in enrolments:
    if course not in by_course:
        by_course[course] = []  # first member of this group: start an empty list
    by_course[course].append(student)
# {'Python': ['Amara', 'Chen'], 'Data': ['Ben']}
```

`by_course.setdefault(course, []).append(student)` does the same in one line.

## 6. Nested data

Real data is usually nested: a list of records, where each record is a dictionary.

```python
students = [
    {"name": "Amara", "course": "Python", "marks": [72, 85, 90]},
    {"name": "Ben", "course": "Data", "marks": [55, 61, 48]},
]
students[1]["marks"][0]  # 55: the first mark of the second student
```

```text
 students ─► [ {name: "Amara", course: "Python", marks: [72, 85, 90]},
               {name: "Ben",   course: "Data",   marks: [55, 61, 48]} ]
                    │
 students[1] ───────┘  then ["marks"] → [55, 61, 48]  then [0] → 55
```

Read nested access **from left to right**, one step at a time, and say what each step gives you. This is
exactly the shape of **JSON**, the format most web APIs and configuration files use (lecture 18 reads and
writes JSON files).

## Examples

- [`examples/phone_book.py`](examples/phone_book.py): add, change, remove, `get` versus `[ ]`, and the
  three ways to loop.
- [`examples/counting_and_grouping.py`](examples/counting_and_grouping.py): word frequencies, the most
  common word, and students grouped by course.
- [`examples/nested_records.py`](examples/nested_records.py): a list of student dictionaries, averages,
  and a report.

## How to think about it

- **"Look up X by Y" means a dictionary with Y as the key.** Price by product, student by ID, count by
  word.
- **Know what the key is and what the value is** before you write the first line. Write it as a comment:
  `# key: course name, value: list of student names`.
- **For nested data, unpack it step by step** in your head, or print each level while you work.

## Common mistakes

- `d[key]` for a key that may be missing (KeyError); use `get` or check `in` first.
- Expecting `x in d` to search the values: it checks the **keys** (`x in d.values()` checks values).
- Using a list as a key: `TypeError: unhashable type: 'list'`.
- Changing a dictionary's size while looping over it (`RuntimeError`); loop over `list(d)` instead.

## Exercises

1. **Letter frequency.** Count each letter (ignore spaces and case) in `"Hello World"`.
2. **Invert.** Turn `{"a": 1, "b": 2, "c": 3}` into `{1: "a", 2: "b", 3: "c"}`.
3. **Stock update.** Apply a list of `(product, change)` updates to a stock dictionary; products not in
   stock yet start at 0.
4. **Group by first letter.** Group `["apple", "avocado", "banana", "blueberry", "cherry"]` by their first
   letter.
5. **Most common.** Find the most common word in a sentence, and how often it appears.
6. **Sales per region.** From a list of sales records `{"region": ..., "amount": ...}`, compute the total
   per region and print the regions from highest to lowest total.

Solutions: [`solutions.py`](solutions.py)

## Summary

- A dict maps unique, immutable keys to values; lookup by key is fast.
- `d[k] = v` adds or replaces; `del d[k]` / `d.pop(k)` removes; `d.get(k, default)` avoids KeyError.
- Loop with `for k, v in d.items():`.
- Counting: `counts[x] = counts.get(x, 0) + 1`. Grouping: a dict of lists.
- Nested data (lists of dicts) is the shape of JSON; read it one step at a time.

## Official documentation

- [The Python Tutorial, 5.5. Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Mapping types: `dict`](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)
- [The Python Tutorial, 5.6. Looping techniques](https://docs.python.org/3/tutorial/datastructures.html#looping-techniques)

[Course index](../../README.md) · Previous: [Lecture 10](../10-tuples-and-sets/README.md) ·
Next: [Lecture 12 · Functions](../12-functions/README.md)
