# Lecture 1 · Getting started: what a program is

## In this lecture you will learn

- what a program is, and what "the computer does exactly what you say" really means;
- the two ways to run Python: the interactive prompt and script files;
- `print()`, comments, and how Python reads a file **from top to bottom**;
- how to read an **error message** calmly and find the mistake.

## 1. What is a program?

A program is a list of **instructions** that a computer follows, **one after the other, exactly as
written**. Think of a recipe:

```text
1. Boil 1 litre of water.
2. Add 200 g of pasta.
3. Wait 10 minutes.
4. Drain the water.
```

A human cook fills gaps with common sense ("obviously I need a pot"). A computer has **no common
sense**: it does precisely what each instruction says, in precisely that order, and nothing else. If
step 4 came before step 2, it would drain the water and then add pasta to an empty pot without
complaining. Most of programming is learning to give instructions that are **complete and in the
right order**.

**Python** is a programming language: a precise way of writing such instructions that is still easy
for humans to read. A program called the **Python interpreter** reads your instructions and carries
them out.

```mermaid
flowchart LR
    A["You write instructions<br/>in a .py file"] --> B["The Python interpreter<br/>reads them one by one"]
    B --> C["The computer carries them out<br/>(prints, calculates, saves files...)"]
```

## 2. Two ways to run Python

**The interactive prompt (REPL)**: open a terminal and type `python` (on some systems `python3` or
`py`). You get a `>>>` prompt. Type an instruction, press Enter, and Python answers immediately:

```python
>>> 2 + 3
5
>>> print("Hello")
Hello
>>> exit()
```

REPL means *Read, Evaluate, Print, Loop*: it reads your line, works it out, prints the result, and
waits for the next one. It is perfect for trying small things.

**A script file**: write your instructions in a text file ending in `.py`, then run the whole file:

```bash
python hello.py
```

Scripts are how real programs are written: you can save them, change them and run them again.
In this course you will use both: the REPL to experiment, files to build programs.

## 3. Your first program: `print`

```python
print("Hello, world!")
```

- `print` is a **function**: a named action that Python already knows.
- The parentheses `( )` hold what you give to the function, its **argument**.
- `"Hello, world!"` is a **string**: text, written between quotes (single `'...'` or double `"..."`,
  both work; just do not mix them on the same string).

`print` can take several arguments, separated by commas. It puts a space between them and starts a new
line at the end. Both can be changed:

```python
print("Total:", 42, "rand")  # Total: 42 rand
print("2026", "10", "25", sep="-")  # 2026-10-25
print("Loading", end="...")  # Loading...   (no new line)
print("done")  # done   (continues on the same line)
```

## 4. Comments

Anything after `#` on a line is a **comment**. Python ignores it; it is for humans.

```python
# Calculate the price with VAT (15% in South Africa)
print(100 * 1.15)  # prints 115.0
```

**Advice:** comment *why* you do something, not *what* the code obviously does. `x = x + 1  # add one
to x` helps nobody; `x = x + 1  # count the header line too` does.

## 5. Python reads from top to bottom

Python runs a file **one line at a time, from the first line to the last**. Each line finishes before
the next one starts.

```text
 line 1   print("1. Wake up")        ──►  1. Wake up
 line 2   print("2. Brush teeth")    ──►  2. Brush teeth
 line 3   print("3. Go to class")    ──►  3. Go to class
```

Swap two lines and the output swaps too. This sounds obvious, but "the computer did it in the wrong
order" is almost always "I wrote it in the wrong order". Later lectures add ways to **repeat** lines
(loops), **skip** lines (decisions) and **jump** to named blocks (functions), but the basic rule
stays: one instruction at a time, in order.

## 6. Errors are messages, not disasters

Everyone writes code with mistakes, every day. Python tells you exactly what went wrong, if you read
the message. There are two big families:

**Syntax errors**: the code is not valid Python, so Python refuses to start at all.

```python
print("Hello"
```

```text
  File "hello.py", line 1
    print("Hello"
         ^
SyntaxError: '(' was never closed
```

**Runtime errors (exceptions)**: the code is valid, but something goes wrong while it runs. The lines
before the error *do* run.

```python
print("Start")
print(mesage)
print("End")
```

```text
Start
Traceback (most recent call last):
  File "demo.py", line 2, in <module>        ◄── 2. where: file and line number
    print(mesage)
          ^^^^^^
NameError: name 'mesage' is not defined      ◄── 1. read this FIRST: what went wrong
```

**How to read a traceback:** start at the **last line** (the kind of error and a description), then go
up to find the **file and line number**. Here: on line 2 we used a name Python does not know, because
of a typo (`mesage` instead of `message`). Note that `Start` was printed but `End` was not: the program
stopped at the error.

| Error | Usually means |
|---|---|
| `SyntaxError` | a missing bracket, quote or colon; a typo in a keyword |
| `NameError` | a misspelled name, or a name used before it was created |
| `TypeError` | an operation on the wrong kind of value, like `"age: " + 25` |
| `IndentationError` | the spaces at the start of a line are wrong (lecture 6) |

## Examples

Run them, read the output, then change them and run again.

- [`examples/hello.py`](examples/hello.py): `print` with several arguments, `sep` and `end`.
- [`examples/top_to_bottom.py`](examples/top_to_bottom.py): the order of lines decides the order of
  output.
- [`examples/reading_errors.py`](examples/reading_errors.py): runs small broken programs and shows the
  error each one produces, and what the fix is.

```console
$ python lectures/01-getting-started/examples/reading_errors.py
broken code:   print("Hello"
error:         SyntaxError: '(' was never closed
fix:           print("Hello")
...
```

## How to think about it

- **Small steps.** Write two or three lines, run, check, continue. Beginners who write fifty lines
  before running anything spend their evening hunting one bug among fifty lines.
- **Predict, then run.** Before you press Enter, say what you expect to see. When the output differs,
  you have learned something precise about how Python works.
- **The computer is not wrong, and it is not against you.** When the output surprises you, the
  instructions said something different from what you meant. Find the line where they differ.

## Common mistakes

- Typing `Print` or `PRINT`: Python is **case-sensitive**; only `print` exists.
- Forgetting the quotes: `print(Hello)` looks for a *name* called `Hello` (NameError).
- Mixing quotes: `print("Hello')` is a SyntaxError.
- Running `python hello.py` from the wrong folder: "No such file or directory". Use `cd` to go to the
  folder that contains the file first.

## Exercises

1. **Name card.** Print a card with your name, your course and your city on three lines, surrounded by
   a border of `*` characters.
2. **One line, many parts.** Using a single `print` call with `sep`, print the date `25/10/2026`
   from the three values `25`, `10` and `2026`.
3. **Progress bar.** Using `end`, print `Downloading` followed by five dots on the same line, then
   `complete` (six `print` calls, one line of output).
4. **Fix the bugs.** Each line has one mistake. Predict the error, then fix it:
   `print("Python is fun)`, `Print("Hello")`, `print(Hello)`, `print("Total:" 10)`.

Solutions: [`solutions.py`](solutions.py)

## Summary

- A program is a list of instructions, executed exactly, one by one, top to bottom.
- Use the REPL to experiment and `.py` files to write programs.
- `print(...)` shows values; `sep` and `end` control the spacing; `#` starts a comment.
- Errors tell you **what** went wrong (last line) and **where** (file and line). Read them.

## Official documentation

- [The Python Tutorial, 2. Using the Python interpreter](https://docs.python.org/3/tutorial/interpreter.html)
- [Built-in functions: `print`](https://docs.python.org/3/library/functions.html#print)
- [The Python Tutorial, 8. Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)

[Course index](../../README.md) · Next: [Lecture 2 · Values, types and variables](../02-values-types-and-variables/README.md)
