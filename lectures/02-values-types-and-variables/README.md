# Lecture 2 · Values, types and variables

## In this lecture you will learn

- what **values** and **types** are: whole numbers, decimals, text, true/false, and "nothing";
- what a **variable** really is in Python: a **name attached to a value**, not a box;
- what happens, step by step, when you write `x = x + 1`;
- the rules and good habits for naming variables;
- why `0.1 + 0.2` is not exactly `0.3`.

## 1. Values and their types

Everything a program works with is a **value**: `42`, `3.14`, `"Thandi"`, `True`. Every value has a
**type**, which decides what you can do with it. `type()` tells you the type:

| Type | Meaning | Examples | Typical operations |
|---|---|---|---|
| `int` | whole numbers, any size | `0`, `42`, `-7`, `2**100` | `+ - * // % **` |
| `float` | numbers with a decimal point | `3.14`, `-0.5`, `1e6` | `+ - * /`, rounding |
| `str` | text ("string" of characters) | `"Hello"`, `'R2,500'`, `""` | joining, searching, slicing (lecture 4) |
| `bool` | truth values | `True`, `False` | decisions (lecture 6) |
| `NoneType` | "no value" | `None` | marking "nothing here yet" |

```python
>>> type(42)
<class 'int'>
>>> type("42")
<class 'str'>
```

`42` and `"42"` look alike but are completely different: one is a number you can calculate with, the
other is two characters of text. The type matters:

```python
>>> 42 + 8
50
>>> "42" + "8"
'428'          # joining text, not adding numbers
>>> "42" + 8
TypeError: can only concatenate str (not "int") to str
```

## 2. Variables: names attached to values

A **variable** is a name you give to a value so that you can use it later. You create one with `=`,
the **assignment** operator:

```python
price = 250
```

Read it as "**let the name `price` refer to the value 250**", not as "price equals 250". The common
picture of a variable as a *box that contains a value* is misleading in Python. A better picture is a
**label (a name tag) tied to a value**:

```text
   names               values (objects in memory)
  ┌───────┐
  │ price │ ─────────► 250
  └───────┘
```

Now watch what assignment really does:

```python
a = 10
b = a  # b is tied to the SAME value as a
a = 20  # a is moved to a new value; b is not affected
```

```text
after  a = 10        after  b = a          after  a = 20

 a ──► 10             a ──► 10              a ──► 20
                      b ──┘                 b ──► 10
```

`b = a` does not create a link between the *names*; it ties `b` to whatever `a` refers to at that
moment. Moving `a` later leaves `b` where it was. (With numbers and text this picture and the box
picture give the same results. With lists, in lecture 9, only the label picture explains what you
see, so learn it now.)

## 3. Updating a variable: `x = x + 1`

In mathematics, `x = x + 1` is nonsense. In Python it is one of the most common lines you will write.
The rule: **Python works out the right-hand side first, using the current values, then ties the name
on the left to the result.**

```text
count = 5
count = count + 1

step 1: evaluate the right side:  count + 1  →  5 + 1  →  6
step 2: tie the name to it:       count ──► 6
```

Shortcuts exist for this pattern: `count += 1` means `count = count + 1`; likewise `-=`, `*=`, `/=`.

**Trace tables** are the best tool for understanding code like this. Write one column per variable,
one row per line, and fill in the values as Python would:

```python
a = 3
b = 4
a = a + b
b = a - b
a = a - b
```

| line | a | b |
|---|---|---|
| `a = 3` | 3 | |
| `b = 4` | 3 | 4 |
| `a = a + b` | 7 | 4 |
| `b = a - b` | 7 | 3 |
| `a = a - b` | 4 | 3 |

The values of `a` and `b` have been swapped. (Python has a simpler way: `a, b = b, a`.)

## 4. Naming variables

Rules (otherwise you get a `SyntaxError`):

- letters, digits and underscores only; must not start with a digit (`total2` yes, `2total` no);
- case matters: `age`, `Age` and `AGE` are three different names;
- not a Python keyword (`if`, `for`, `class`, `True`, ...).

Good habits (PEP 8, the Python style guide):

- use `lowercase_with_underscores`: `total_price`, `student_count`;
- choose names that say what the value **means**: `seconds_per_day = 86400` instead of `x = 86400`;
- use `UPPER_CASE` for values that should not change, "constants": `VAT_RATE = 0.15`;
- avoid names of built-in functions like `print`, `type`, `list`, `str`: `list = [1, 2]` hides the
  real `list` for the rest of the program.

## 5. A surprise about decimals

```python
>>> 0.1 + 0.2
0.30000000000000004
```

Computers store `float` values in binary, and most decimal fractions (like 0.1) cannot be written
exactly in binary, just as 1/3 cannot be written exactly in decimal (0.3333...). The tiny errors are
normal and happen in every language. Consequences:

- **never compare floats with `==`**: use `round(x, 2) == 0.3` or `math.isclose(x, 0.3)`;
- for money, count in cents with `int`, or use the `decimal` module (lecture 19).

`int` has no such problem: integers are exact, and they can be as large as memory allows (`2**100` is
fine).

## Examples

- [`examples/variables_are_labels.py`](examples/variables_are_labels.py): assignment, reassignment and
  `b = a`, with `id()` showing which value each name refers to.
- [`examples/types_tour.py`](examples/types_tour.py): every basic type, big integers, and float
  precision.
- [`examples/trace_table.py`](examples/trace_table.py): prints the trace table of the swap above,
  computed by running the lines one by one.

## How to think about it

- When you read `=`, say "**is tied to**" or "**becomes**", never "equals".
- When a line has a name on both sides, do it in two steps: right side first (old values), then the
  name on the left.
- When code confuses you, make a **trace table** on paper. Professionals do this too; they just do it
  in their heads after enough practice.

## Common mistakes

- Using a variable before giving it a value: `NameError: name 'total' is not defined`.
- Confusing `"5"` (text) with `5` (number): `"5" + 5` is a `TypeError`; `"5" * 3` is `"555"`.
- Typos in names: `totl = total + 1` silently creates a *new* variable `totl`.
- Writing `5 = x`: the name must be on the left.

## Exercises

1. **Predict the type** of each value, then check with `type()`: `7`, `7.0`, `"7"`, `True`, `None`,
   `3 / 1`, `3 // 1`.
2. **Trace it.** Make a trace table for: `x = 2`, `y = x * 3`, `x = y - x`, `y = y + x`, `x = x * x`.
   What are the final values?
3. **Swap.** Given `left = "salt"` and `right = "pepper"`, swap them in two ways: with a temporary
   variable, and with `left, right = right, left`.
4. **Seconds in a year.** Using well-named variables (`SECONDS_PER_MINUTE`, ...), compute the number
   of seconds in a non-leap year.
5. **Fix the names.** Which are invalid, and which are valid but bad style? `2nd_place`, `my-score`,
   `class`, `Total`, `x`, `average_mark`, `print`.

Solutions: [`solutions.py`](solutions.py)

## Summary

- Every value has a type: `int`, `float`, `str`, `bool`, `None`. The type decides what you can do.
- A variable is a **name tied to a value**; `=` ties (or re-ties) a name.
- `x = x + 1`: right side first with the old value, then re-tie the name.
- Name things for what they mean, in `lower_case_with_underscores`.
- Floats are approximate; never compare them with `==`.

## Official documentation

- [The Python Tutorial, 3.1. Using Python as a calculator](https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator)
- [Built-in types](https://docs.python.org/3/library/stdtypes.html)
- [Floating-point arithmetic: issues and limitations](https://docs.python.org/3/tutorial/floatingpoint.html)
- [PEP 8: naming conventions](https://peps.python.org/pep-0008/#naming-conventions)

[Course index](../../README.md) · Previous: [Lecture 1](../01-getting-started/README.md) ·
Next: [Lecture 3 · Operators and expressions](../03-operators-and-expressions/README.md)
