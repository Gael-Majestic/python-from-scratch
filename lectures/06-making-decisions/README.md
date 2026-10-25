# Lecture 6 · Making decisions: `if`, `elif`, `else`

## In this lecture you will learn

- how a program **chooses** which lines to run with `if`, `elif` and `else`;
- what **indentation** means in Python, and why it is not decoration;
- why the **order** of `elif` branches matters;
- how to keep conditions readable: nested versus combined conditions, decision tables;
- the conditional expression `a if condition else b`, and the `match` statement.

## 1. `if`: run some lines only when a condition is true

Until now, every line ran. With `if`, some lines run only when a condition is `True`:

```python
temperature = 31
if temperature > 30:
    print("It is hot.")
    print("Drink water.")
print("Have a nice day.")
```

```mermaid
flowchart TD
    A["temperature = 31"] --> B{"temperature > 30 ?"}
    B -- True --> C["print 'It is hot.'<br/>print 'Drink water.'"]
    B -- False --> D
    C --> D["print 'Have a nice day.'"]
```

The anatomy:

```text
if temperature > 30:          ← the keyword if, a condition, and a colon
    print("It is hot.")       ← the BLOCK: every indented line belongs to the if
    print("Drink water.")
print("Have a nice day.")     ← back at the left margin: the block has ended; this always runs
```

## 2. Indentation is the structure

Python uses **indentation** (spaces at the start of a line) to know which lines belong to the `if`.
Other languages use braces `{ }`; Python uses the layout itself. The convention is **4 spaces** per
level (your editor inserts them when you press Tab).

```python
if temperature > 30:
    print("It is hot.")
print("Drink water.")  # NOT in the block: runs on cold days too
```

Moving one line left or right changes what the program does. An `IndentationError` means Python could
not make sense of the indentation, usually a block with no indented line, or a mix of tabs and
spaces.

## 3. `else` and `elif`: choosing between alternatives

`else` runs when the condition is false. `elif` ("else if") tests another condition. Python tests the
conditions **from top to bottom** and runs **only the first block whose condition is true**; the rest
are skipped.

```python
mark = 68
if mark >= 75:
    symbol = "A (distinction)"
elif mark >= 60:
    symbol = "B"
elif mark >= 50:
    symbol = "C (pass)"
else:
    symbol = "F (fail)"
```

```mermaid
flowchart TD
    S["mark = 68"] --> Q1{"mark >= 75?"}
    Q1 -- yes --> A["A"]
    Q1 -- no --> Q2{"mark >= 60?"}
    Q2 -- yes --> B["B  ← 68 stops here"]
    Q2 -- no --> Q3{"mark >= 50?"}
    Q3 -- yes --> C["C"]
    Q3 -- no --> F["F"]
```

Exactly one of the four blocks runs. Because Python stops at the first true condition, the branch
`elif mark >= 60` does not need `and mark < 75`: we only get there when `mark >= 75` was false.

### The order matters

Write the same chain with the conditions in the wrong order:

```python
if mark >= 50:
    symbol = "C (pass)"
elif mark >= 75:  # never reached for any mark >= 50 !
    symbol = "A (distinction)"
```

A mark of 90 is `>= 50`, so it gets a C, and the A branch can never run. **Rule: with ranges, test the
most demanding condition first** (or make every condition exact, like `50 <= mark < 60`).

## 4. Nested or combined?

Conditions can be nested inside each other:

```python
if age >= 18:
    if has_ticket:
        print("Welcome")
    else:
        print("Buy a ticket first")
else:
    print("Adults only")
```

When each combination leads to a different outcome, nesting is clear. When only one combination
matters, combine the conditions instead, which avoids deep indentation:

```python
if age >= 18 and has_ticket:
    print("Welcome")
```

For rules with several inputs, write a **decision table** before the code. A cinema's prices:

| Age | Student | Weekend | Price |
|---|---|---|---|
| under 12 | – | – | R50 |
| 12 or more | yes | no | R60 |
| 12 or more | yes | yes | R80 |
| 12 or more | no | no | R90 |
| 12 or more | no | yes | R110 |

Every row is one path through the code. Checking that each row gives the right price is how you test
the code (see `examples/ticket_prices.py`).

## 5. Short forms

**Conditional expression** (one value or another, in a single line):

```python
status = "adult" if age >= 18 else "minor"
```

Use it for simple choices between two values; use a full `if` when you need to *do* several things.

**`match`** (Python 3.10+) compares one value against several patterns, a tidy alternative to long
`elif` chains that test the same variable for equality:

```python
match command:
    case "start":
        print("Starting")
    case "stop" | "quit":  # | means "or"
        print("Stopping")
    case _:  # _ matches anything else, like else
        print("Unknown command")
```

`match` can do far more (matching the shape of data), but this use alone already makes menus and
command handling clearer.

## Examples

- [`examples/grades.py`](examples/grades.py): marks to symbols, and what happens when the `elif`
  branches are in the wrong order.
- [`examples/ticket_prices.py`](examples/ticket_prices.py): the cinema decision table, implemented and
  checked row by row.
- [`examples/commands.py`](examples/commands.py): `match` for a menu, and the conditional expression.

## How to think about it

- **Draw the flowchart** (a quick sketch is enough) whenever there are more than two branches. Each
  diamond is a condition, each path a possible run.
- **Test every branch.** A condition that is never true in your tests may hide a bug for months. For
  ranges, test the **boundaries**: 49, 50, 74, 75.
- **Make the "else" case explicit in your head.** For every `if`, ask "and what if not?". Many bugs are
  the case nobody thought about (a mark of exactly 75, a negative age, an empty name).

## Common mistakes

- Forgetting the colon: `if mark >= 50` → `SyntaxError: expected ':'`.
- `=` instead of `==`: `if mark = 50:` is a `SyntaxError`.
- Wrong indentation: a line that should be in the block is not (or the other way round).
- Range conditions in the wrong order, so a branch can never be reached.
- `if x == 1 or 2:` (always true; see lecture 3).

## Exercises

1. **Even or odd.** Print whether a number is even or odd.
2. **Largest of three.** Find the largest of three numbers using only `if`/`elif`/`else` (no `max`).
3. **Leap year** with `if`/`elif`/`else` instead of one long expression (rules in lecture 3).
4. **Triangles.** Given three side lengths, print `"equilateral"`, `"isosceles"`, `"scalene"`, or
   `"not a triangle"` (each side must be shorter than the sum of the other two).
5. **Electricity bill.** The first 50 kWh cost R1.50 each, the next 100 kWh R2.00 each, everything
   above 150 kWh R2.75 each. Compute the bill for 30, 120 and 200 kWh.
6. **Flatten.** Rewrite this with a single `if` and a combined condition:
   `if logged_in:` / `if is_admin:` / `print("Admin panel")`.

Solutions: [`solutions.py`](solutions.py)

## Summary

- `if` runs its indented block only when the condition is true; `else` handles the rest; `elif`
  chains more alternatives. Only the **first** true branch runs.
- Indentation (4 spaces) defines blocks; it is part of the language.
- With ranges, test the most demanding condition first; test the boundaries.
- Plan complex rules with a decision table; prefer combined conditions to deep nesting.
- `x if cond else y` for simple choices; `match` for many cases of one value.

## Official documentation

- [The Python Tutorial, 4.1. `if` statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [The Python Tutorial, 4.7. `match` statements](https://docs.python.org/3/tutorial/controlflow.html#match-statements)
- [Language Reference, 6.13. Conditional expressions](https://docs.python.org/3/reference/expressions.html#conditional-expressions)
- [PEP 8: indentation](https://peps.python.org/pep-0008/#indentation)

[Course index](../../README.md) · Previous: [Lecture 5](../05-input-output-and-conversion/README.md) ·
Next: [Lecture 7 · `while` loops](../07-while-loops/README.md)
