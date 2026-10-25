# Lecture 5 · Input, output and type conversion

## In this lecture you will learn

- how programs talk to people: **input → processing → output**;
- `input()`, and the most important fact about it: **it always gives you text**;
- converting between types with `int()`, `float()`, `str()` and `bool()`, and what happens when a
  conversion is impossible;
- how to plan and write a small complete program.

## 1. Input, processing, output

Almost every program has the same shape:

```mermaid
flowchart LR
    I["INPUT<br/>get data<br/>(keyboard, file, network)"] --> P["PROCESSING<br/>calculate, decide, transform"]
    P --> O["OUTPUT<br/>show or save the result<br/>(screen, file, network)"]
```

A tip calculator: input the bill and the tip percentage; process: compute the tip and the total;
output: print them. When you plan a program, start by writing these three boxes down in plain words.

## 2. `input()` reads a line of text

```python
name = input("What is your name? ")
print(f"Hello, {name}!")
```

`input(prompt)` prints the prompt, **waits** until the user types something and presses Enter, and
returns what they typed **as a string**, always, even if they typed digits:

```python
>>> age = input("Age: ")
Age: 20
>>> age
'20'             # text, with quotes
>>> age + 1
TypeError: can only concatenate str (not "int") to str
```

```text
 keyboard: 2 0 Enter   ──►  input() returns "20"   (a str, two characters)
                             int("20")  ──►  20     (an int, a number)
```

So the rule is: **convert input before you calculate with it.**

```python
age = int(input("Age: "))
print(f"Next year you will be {age + 1}.")
```

> **About the examples in this course.** Programs that wait for a keyboard cannot run automatically,
> so in the example files the "typed" answers are written in the code, with the real `input(...)` call
> in a comment next to them. To try the real thing, copy the `input` version into a file or the REPL.

## 3. Type conversion

| Function | Converts to | Works | Fails (ValueError) |
|---|---|---|---|
| `int(x)` | whole number | `int("42")` → 42, `int(3.9)` → 3 (cuts the decimals off) | `int("3.5")`, `int("forty")`, `int("")` |
| `float(x)` | decimal number | `float("3.5")` → 3.5, `float("42")` → 42.0 | `float("3,5")`, `float("abc")` |
| `str(x)` | text | `str(42)` → `"42"`, `str(3.5)` → `"3.5"` | (always works) |
| `bool(x)` | True/False | `bool(0)` → False, `bool("hi")` → True | (always works, see warning) |

Things to know:

- `int("3.5")` fails, but `int(float("3.5"))` gives 3. `int()` **truncates** (cuts off) decimals; use
  `round(3.7)` (→ 4) to round.
- `int(" 42 ")` works: surrounding spaces are ignored.
- **Warning:** `bool("False")` is `True`! Any non-empty string is true (lecture 3). To read a yes/no
  answer, compare the text: `answer.strip().lower() in ("y", "yes")`.
- When a conversion is impossible, Python raises a `ValueError`. Lecture 17 shows how to catch it and
  ask again; for now, `text.isdigit()` lets you check first: `"42".isdigit()` is `True`,
  `"4.2".isdigit()` and `"-4".isdigit()` are `False`.

## 4. Reading several values at once

Users often type several values on one line. Split the text, then convert each piece:

```python
line = input("Enter width and height: ")  # user types: 12 7
width_text, height_text = line.split()  # ["12", "7"] unpacked into two names
width, height = int(width_text), int(height_text)
print(f"Area: {width * height}")  # Area: 84
```

## 5. Writing a complete small program

A program is easier to write when you plan before typing:

1. **What goes in?** The bill amount (rand) and the tip percentage.
2. **What comes out?** The tip and the total, in rand with two decimals.
3. **How do I get from one to the other?** tip = bill × percentage / 100; total = bill + tip.
4. **Write it in that order**: input, convert, calculate, output.

```python
bill = float(input("Bill amount (R): "))
percent = float(input("Tip percentage: "))
tip = bill * percent / 100
total = bill + tip
print(f"Tip:   R{tip:,.2f}")
print(f"Total: R{total:,.2f}")
```

## Examples

- [`examples/input_is_text.py`](examples/input_is_text.py): what `input()` returns, why `"20" + 1`
  fails, and converting first.
- [`examples/conversions.py`](examples/conversions.py): every conversion in the table, including the
  failures and the `bool("False")` surprise.
- [`examples/tip_calculator.py`](examples/tip_calculator.py): the planned program from section 5, with
  several pretend users.

## How to think about it

- **Know the type of every variable.** After `x = input()`, `x` is a `str`. After `x = int(x)`, it is
  an `int`. When you get a `TypeError`, ask "what type is each value here?".
- **Convert once, at the border.** Convert input right where it comes in, then work with real numbers
  everywhere else. Convert back to text only for output (f-strings do this for you).
- **Never trust input.** Users type spaces, commas, words and nothing at all. Decide what your program
  should do with each (lecture 17 gives you the tools).

## Common mistakes

- Calculating with the raw `input()` text: `TypeError`, or `"5" * 3 == "555"`.
- `int(input())` when the user types a decimal: `ValueError: invalid literal for int()`.
- Using a comma as the decimal separator: `float("3,5")` fails; Python only understands `3.5`.
- `bool(input("Continue? "))`: always `True` unless the user types nothing.

## Exercises

1. **Next year.** Ask for a name and an age, then print `"<name>, next year you will be <age+1>."`.
2. **BMI.** Ask for weight (kg) and height (m); print the BMI (weight / height²) with one decimal.
3. **Explain and fix.** Why does `int("12.5")` fail? Give two different ways to turn the text `"12.5"`
   into the number 12 (or 13).
4. **Three numbers on one line.** The user types `12 7 30`. Print their sum and their average (two
   decimals).
5. **Predict** `bool(0)`, `bool(-1)`, `bool("0")`, `bool("")`, `bool(" ")`, `bool("False")`, `bool(None)`.

Solutions: [`solutions.py`](solutions.py)

## Summary

- Programs are input → processing → output; plan those three steps first.
- `input()` always returns a string: convert it before calculating.
- `int()`, `float()`, `str()`, `bool()` convert; impossible conversions raise `ValueError`.
- `bool("False")` is `True`; compare text to read yes/no answers.

## Official documentation

- [Built-in functions: `input`](https://docs.python.org/3/library/functions.html#input),
  [`int`](https://docs.python.org/3/library/functions.html#int),
  [`float`](https://docs.python.org/3/library/functions.html#float),
  [`str`](https://docs.python.org/3/library/functions.html#func-str),
  [`bool`](https://docs.python.org/3/library/functions.html#bool)
- [The Python Tutorial, 7. Input and output](https://docs.python.org/3/tutorial/inputoutput.html)

[Course index](../../README.md) · Previous: [Lecture 4](../04-strings/README.md) ·
Next: [Lecture 6 · Making decisions](../06-making-decisions/README.md)
