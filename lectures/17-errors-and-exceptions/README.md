# Lecture 17 · Errors and exceptions

## In this lecture you will learn

- what an **exception** is, and how to read a traceback that goes through several functions;
- how to **catch** exceptions with `try` / `except`, and when to use `else` and `finally`;
- how to make programs survive bad input: the **validation loop**;
- how to **raise** your own exceptions, including your own exception types;
- the two styles "ask permission" and "ask forgiveness", and the mistakes that hide bugs.

## 1. Exceptions

When something goes wrong while a program runs (a file is missing, text cannot become a number, a key
does not exist), Python creates an **exception** object describing the problem and **raises** it. The
current function stops immediately, then the function that called it, and so on up the call stack
(lecture 13), until some code **catches** the exception or the program ends with a traceback.

```python
def read_age(text):
    return int(text)  # line 2


def describe(text):
    age = read_age(text)  # line 5
    return f"{age} years old"


describe("twenty")  # line 8
```

```text
Traceback (most recent call last):
  File "demo.py", line 8, in <module>          ← oldest call: the main program
    describe("twenty")
  File "demo.py", line 5, in describe          ← which called describe
    age = read_age(text)
  File "demo.py", line 2, in read_age          ← which called read_age: the error happened here
    return int(text)
ValueError: invalid literal for int() with base 10: 'twenty'      ← WHAT went wrong
```

Read it bottom-up: the last line says **what**, the lines just above say **where**, and the rest shows
**how the program got there**. Often the real mistake is not on the last line of your code but in a caller
that passed a bad value.

Common exception types:

| Exception | Typical cause |
|---|---|
| `ValueError` | right type, wrong value: `int("twenty")` |
| `TypeError` | wrong type: `"5" + 5`, calling something that is not a function |
| `KeyError` | missing dictionary key |
| `IndexError` | list index out of range |
| `ZeroDivisionError` | dividing by zero |
| `FileNotFoundError` | opening a file that does not exist (lecture 18) |
| `AttributeError` | `None.upper()`, a misspelled method name |
| `NameError` | a name that was never defined |

## 2. Catching exceptions: `try` / `except`

```python
text = input("Age: ")
try:
    age = int(text)  # code that might fail
except ValueError:
    print("Please type a number.")  # runs only if a ValueError happened in the try block
```

The full form has two optional extra blocks:

```python
try:
    result = total / count  # 1. try this
except ZeroDivisionError:
    print("No items, no average.")  # 2a. if that exception happened
except TypeError as error:  #     several except blocks, checked in order
    print(f"Bad data: {error}")  #     "as error" gives you the exception object
else:
    print(f"Average: {result}")  # 2b. only if NO exception happened
finally:
    print("Done.")  # 3. ALWAYS, error or not (clean-up: close files, connections)
```

```mermaid
flowchart TD
    T["try block"] -->|no exception| E["else block"]
    T -->|exception matches an except| X["that except block"]
    T -->|exception matches no except| F2["finally block,<br/>then the exception continues upwards"]
    E --> F["finally block"]
    X --> F
    F --> N["the rest of the program"]
```

Keep the `try` block **small**: only the line(s) that can raise the exception you expect. Put the code that
should run only on success in `else`, so that an unexpected error there is not caught by mistake.

## 3. Pattern: the validation loop

Combine a `while` loop (lecture 7) with `try` to keep asking until the input is acceptable:

```python
while True:
    text = input("Mark (0-100): ")
    try:
        mark = int(text)
    except ValueError:
        print("That is not a whole number.")
        continue  # ask again
    if 0 <= mark <= 100:
        break  # valid: leave the loop
    print("The mark must be between 0 and 100.")
```

## 4. Raising exceptions

Your own functions should **raise** an exception when they are asked to do something impossible, instead
of returning a strange value or printing a message:

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError(f"amount must be positive, got {amount}")
    if amount > balance:
        raise ValueError(f"insufficient funds: balance {balance}, requested {amount}")
    return balance - amount
```

Why raise instead of `print("error")` and `return None`?

- The caller **cannot ignore** an exception by accident; a `None` slips silently into the next calculation.
- The function does not decide how to *report* the problem (a message box, a web page, a log): the
  caller does, by catching it.
- The message travels with the exception, so the traceback explains itself.

For problems specific to your program, define your own exception type. A new type is one line, made by
**inheriting** from `Exception` (inheritance is lecture 22; for now, copy the pattern):

```python
class InsufficientFundsError(Exception):
    """Raised when a withdrawal is larger than the balance."""


raise InsufficientFundsError("balance 100, requested 250")
```

Callers can then catch exactly that problem: `except InsufficientFundsError:`.

## 5. Ask permission, or ask forgiveness?

- **LBYL** ("look before you leap"): check first. `if key in d: value = d[key]`.
- **EAFP** ("easier to ask forgiveness than permission"): try, and handle the failure.
  `try: value = d[key] except KeyError: ...`

Python code often prefers EAFP, especially when checking would be complicated or could be out of date by
the time you act (a file can be deleted between "does it exist?" and "open it"). Both are fine; choose the
one that reads more clearly.

## 6. Do not hide bugs

```python
try:
    process(data)
except:  # catches EVERYTHING, even typos (NameError) and Ctrl+C
    pass  # ...and throws the information away
```

This turns every bug into silence: the program "works" but gives wrong results, and you have no traceback
to find out why. Rules:

- catch the **specific** exception you expect (`except ValueError`), never a bare `except:`;
- only catch an exception if you can **do something useful** (ask again, use a default, report it clearly);
- if you cannot handle it, let it propagate: a crash with a traceback is better than a wrong answer.

`assert condition, "message"` is for checking **your own** assumptions while developing ("this list can
never be empty here"); it is not for validating user input, which should use `if` and `raise`.

## Examples

- [`examples/try_except_flow.py`](examples/try_except_flow.py): which of `try`, `except`, `else` and
  `finally` run, for a success and for two different errors.
- [`examples/validation_loop.py`](examples/validation_loop.py): asking until the input is a valid mark,
  with pretend user answers.
- [`examples/raising_errors.py`](examples/raising_errors.py): a bank withdrawal that raises a custom
  exception, a caller that handles it, and a full traceback printed through three functions.

## How to think about it

- **Who can fix this?** The code that knows what to do about a problem should catch it. Low-level functions
  raise; the part of the program that talks to the user catches and explains.
- **Errors are information.** Keep them visible while developing; handle them deliberately in the finished
  program.
- **Fail early and loudly.** Check inputs at the start of a function and raise with a clear message, rather
  than letting a bad value travel far and cause a confusing error later.

## Common mistakes

- A bare `except:` (or `except Exception: pass`) that hides real bugs.
- A huge `try` block, so you do not know which line failed.
- Printing an error message and then continuing as if nothing happened (with an undefined variable).
- Returning error *strings* (`return "error"`) instead of raising: callers mistake them for valid results.

## Exercises

1. **Safe division.** `safe_divide(a, b)` returns `a / b`, or `None` when `b` is zero (catch the exception).
2. **Parse ages.** From `["21", "abc", "35", "", "-4", "40"]`, build a list of valid ages (whole numbers
   0–130) and count how many entries were rejected.
3. **Safe lookup.** `get_item(collection, key)` works for both lists (index) and dicts (key) and returns
   `"missing"` on `IndexError` or `KeyError` (one `except` with a tuple of types).
4. **Validate.** `validate_mark(mark)` raises `ValueError` with a clear message if the mark is not a number
   from 0 to 100, otherwise returns it.
5. **Custom exception.** Define `SensorError` and a function `read_temperature(raw)` that raises it for
   readings below -50 or above 60 (°C). Catch it and print a warning.
6. **`finally`.** Show that a `finally` block runs even when the `try` block returns or raises.

Solutions: [`solutions.py`](solutions.py)

## Summary

- An exception stops the current function and travels up the call stack until caught.
- Tracebacks: bottom line = what, lines above = where and how we got there.
- `try` / `except` (specific types) / `else` (success only) / `finally` (always).
- Raise exceptions with clear messages for impossible requests; define your own types by inheriting from
  `Exception`.
- Never silence errors with a bare `except`; catch only what you can handle.

## Official documentation

- [The Python Tutorial, 8. Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Built-in exceptions and their hierarchy](https://docs.python.org/3/library/exceptions.html)
- [Glossary: EAFP](https://docs.python.org/3/glossary.html#term-EAFP) and
  [LBYL](https://docs.python.org/3/glossary.html#term-LBYL)
- [`traceback` module](https://docs.python.org/3/library/traceback.html)

[Course index](../../README.md) · Previous: [Lecture 16](../16-comprehensions-and-functional-tools/README.md) ·
Next: [Lecture 18 · Files](../18-files/README.md)
