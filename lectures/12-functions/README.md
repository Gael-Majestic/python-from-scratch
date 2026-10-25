# Lecture 12 · Functions

## In this lecture you will learn

- what a function is, and why every real program is built from them;
- how to **define** and **call** a function, and the difference between **parameters** and
  **arguments**;
- **`return` versus `print`**, the most important distinction in this lecture;
- what happens, step by step, when a function is called;
- how to split a problem into small functions (**decomposition**), and how to document them.

## 1. A function is a named, reusable machine

You have been using functions since lecture 1: `print`, `len`, `int`, `input`. Each one takes some
input, does a job, and (usually) gives back a result:

```text
           arguments                         return value
   "Hello" ──────────►┌───────────┐──────────►  5
                      │    len    │
                      └───────────┘
```

Defining your own functions lets you **name** a piece of logic, **reuse** it instead of copying it, and
**think about one small problem at a time**.

## 2. Defining and calling

```python
def area_of_rectangle(width, height):
    """Return the area of a rectangle."""
    area = width * height
    return area


result = area_of_rectangle(4, 3)  # 12
```

```text
def area_of_rectangle(width, height):     ← def, the name, the PARAMETERS in brackets, a colon
    """Return the area of a rectangle."""  ← a docstring: what the function does (optional, recommended)
    area = width * height                  ← the body, indented
    return area                            ← send a value back to whoever called the function

area_of_rectangle(4, 3)                    ← a CALL, with ARGUMENTS 4 and 3
```

- **Parameters** are the names in the definition (`width`, `height`): placeholders.
- **Arguments** are the actual values you pass in a call (`4`, `3`).
- Defining a function does **not** run it. The body runs only when the function is **called**, and
  every call runs it again from the top, with that call's arguments.

## 3. `return` versus `print`

This trips up almost every beginner, so take it slowly.

- `print` **shows** a value on the screen, for a human. The program cannot use what was printed.
- `return` **gives** a value back to the code that called the function. The program can store it,
  calculate with it, pass it on. The function stops at `return`.

```python
def double_print(x):
    print(x * 2)  # shows the result, gives back nothing


def double_return(x):
    return x * 2  # gives the result back


a = double_print(5)  # the screen shows 10... and a is None!
b = double_return(5)  # the screen shows nothing; b is 10
print(b + 1)  # 11: we can keep working with b
```

A function without `return` (or with a bare `return`) gives back the special value **`None`**. So
`a + 1` above would fail with `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`, a
very common error message whose real meaning is "a function I called did not return anything".

**Rule of thumb:** functions that *compute* something should **return** it, and leave printing to the
part of the program that talks to the user. Then the same function can be used in a report, a web page,
a test, or another calculation.

## 4. What happens during a call

```python
def greet(name):
    message = f"Hello, {name}!"
    return message


line = greet("Thandi")
print(line)
```

```mermaid
sequenceDiagram
    participant M as main program
    participant G as greet(name)
    M->>G: call greet("Thandi"): name = "Thandi"
    Note over G: message = "Hello, Thandi!"
    G-->>M: return "Hello, Thandi!"
    Note over M: line = "Hello, Thandi!"
    Note over M: print(line)
```

1. Python evaluates the arguments (`"Thandi"`).
2. It **jumps** into the function and ties each parameter to its argument (`name = "Thandi"`).
3. It runs the body until `return` (or the end).
4. It **jumps back** to the line that made the call, and the call **is replaced by the returned value**:
   `line = greet("Thandi")` becomes `line = "Hello, Thandi!"`.

The variables created inside the function (`message`, `name`) exist only during that call; lecture 13
explains this ("scope") and the call stack in detail.

## 5. Functions calling functions

Functions can use other functions, so you can build big things from small, tested pieces:

```python
def average(numbers):
    return sum(numbers) / len(numbers)


def symbol(mark):
    if mark >= 75:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    return "F"  # reached only if no earlier return ran


def report_line(name, marks):
    avg = average(marks)
    return f"{name:<8}{avg:6.1f}  {symbol(avg)}"
```

Note the `return` inside each branch of `symbol`: a function stops at the first `return` it reaches, so
the final `return "F"` needs no `else`.

## 6. Decomposition: thinking in functions

Faced with a whole program ("produce a class report from a list of marks"), break it into steps you can
describe in one sentence each, and make each step a function:

```text
 make_report
   ├── average(marks)        "the mean of a list of numbers"
   ├── symbol(mark)          "the letter for a mark"
   └── report_line(...)      "one formatted line for one student"
```

Good functions:

- do **one thing**, which their **name** says (a verb: `calculate_vat`, `is_valid_email`, `load_marks`);
- are **short** enough to see at once (often under 20 lines);
- take what they need as **parameters** and **return** their result, instead of reading and changing
  variables outside themselves;
- have a **docstring** saying what goes in and what comes out. `help(average)` shows it.

## Examples

- [`examples/return_vs_print.py`](examples/return_vs_print.py): the same calculation with `print` and
  with `return`, and the `NoneType` error.
- [`examples/call_flow.py`](examples/call_flow.py): functions that announce when they start and return,
  so you can watch the jumps.
- [`examples/class_report.py`](examples/class_report.py): a class report built from small functions.

## How to think about it

- **Name it before you write it.** If you cannot name a function in a few words, it probably does too
  many things.
- **Inputs and output first.** Before the body, decide: what does it need (parameters), what does it give
  back (return)? Write the `def` line and the docstring, then the body.
- **Replace the call with its result** when reading code: `total = price(3) + price(5)` becomes
  `total = 30 + 50` once you know what `price` returns.

## Common mistakes

- Printing instead of returning, then trying to use the "result" (`None`).
- Forgetting the brackets: `result = area_of_rectangle` ties `result` to the function itself; nothing is
  calculated.
- Defining a function and never calling it ("my code does nothing").
- Calling a function before (above) its `def` line has run: `NameError`.
- Code after `return` in the same block: it never runs.

## Exercises

1. **`is_even(n)`** returning `True` or `False`. Use it to print the even numbers from 1 to 10.
2. **Temperatures.** Write `celsius_to_fahrenheit(c)` (F = C × 9/5 + 32) and print a conversion table for
   0, 10, ..., 40 °C.
3. **`count_vowels(text)`** returning the number of vowels.
4. **Reuse.** Write `max_of_two(a, b)`, then `max_of_three(a, b, c)` using only `max_of_two`.
5. **Password check.** `password_problems(pw)` returns a list of problems (shorter than 8, no digit, no
   uppercase letter); an empty list means the password is fine.
6. **Refactor.** A program computes the VAT-inclusive price three times with the same formula copied each
   time. Rewrite it with a function `with_vat(price, rate=0.15)`.

Solutions: [`solutions.py`](solutions.py)

## Summary

- `def name(parameters):` defines; `name(arguments)` calls; the body runs on each call.
- `return` gives a value back and ends the function; without it the function returns `None`.
- `print` is for humans; `return` is for the program. Compute-and-return, print elsewhere.
- A call jumps into the function, ties parameters to arguments, runs, and is replaced by the result.
- Decompose problems into small, well-named functions with docstrings.

## Official documentation

- [The Python Tutorial, 4.8. Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [The Python Tutorial, 4.9.7. Documentation strings](https://docs.python.org/3/tutorial/controlflow.html#documentation-strings)
- [PEP 257, docstring conventions](https://peps.python.org/pep-0257/)
- [Built-in functions](https://docs.python.org/3/library/functions.html) (the functions you get for free)

[Course index](../../README.md) · Previous: [Lecture 11](../11-dictionaries/README.md) ·
Next: [Lecture 13 · Scope and arguments in depth](../13-scope-and-arguments/README.md)
