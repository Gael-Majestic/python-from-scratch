# Lecture 13 · Scope and arguments in depth

## In this lecture you will learn

- **scope**: where a name exists, and why a variable inside a function is invisible outside it;
- the **call stack**: how Python keeps track of calls inside calls;
- the `UnboundLocalError` puzzle and the `global` keyword (and why to avoid it);
- every kind of argument: positional, keyword, default, `*args`, `**kwargs`, keyword-only;
- the **mutable default** trap, and what happens when a function receives a list.

## 1. Each call gets its own room

When a function is called, Python gives that call a private workspace, called a **frame**: think of a
room. The parameters and every variable assigned inside the function live in that room. When the
function returns, the room is cleared away.

```python
def add_tax(price):
    tax = price * 0.15  # tax lives only inside this call
    return price + tax


total = add_tax(100)
print(tax)  # NameError: name 'tax' is not defined
```

```text
 ┌─ global room (the whole file) ───────────┐
 │  add_tax ──► <function>                  │
 │  total   ──► 115.0                       │
 │                                          │
 │   ┌─ room for the call add_tax(100) ─┐   │
 │   │  price ──► 100                   │   │   exists only while the call runs
 │   │  tax   ──► 15.0                  │   │
 │   └──────────────────────────────────┘   │
 └──────────────────────────────────────────┘
```

Names created inside a function are **local**; names created at the top level of the file are
**global**. Two functions can both have a variable called `total` without interfering, because each lives
in its own room. That isolation is exactly what makes functions safe to reuse.

## 2. Looking names up: LEGB

When Python meets a name, it searches these places in order and uses the first match:

1. **L**ocal: the current function's room;
2. **E**nclosing: the rooms of functions this function is defined inside (lecture 24);
3. **G**lobal: the top level of the file;
4. **B**uilt-in: Python's own names (`print`, `len`, ...).

So a function can **read** a global variable:

```python
VAT_RATE = 0.15


def with_vat(price):
    return price * (1 + VAT_RATE)  # VAT_RATE is not local, found in the global room
```

### The `UnboundLocalError` puzzle

```python
count = 0


def increment():
    count = count + 1  # UnboundLocalError: cannot access local variable 'count'
```

Because `count` is **assigned** inside the function, Python decides (before running it) that `count` is a
local name for the whole function. Then `count + 1` tries to read the local `count`, which has no value
yet. The rule: **assigning to a name inside a function makes it local to that function.**

`global count` inside the function would make the assignment change the global variable, but code that
changes globals from inside functions is hard to follow and to test: any function might have changed
anything. Prefer **passing values in and returning results out**:

```python
def increment(count):
    return count + 1


count = increment(count)
```

## 3. The call stack

When functions call functions, the rooms pile up like a stack of plates: each new call goes on top, and
when it returns, it is removed and the one below continues.

```python
def c():
    return 3


def b():
    return c() + 2


def a():
    return b() + 1


a()
```

```text
 time ──►
                      ┌──────┐
             ┌──────┐ │ c()  │ ┌──────┐
    ┌──────┐ │ b()  │ │ b()  │ │ b()  │ ┌──────┐
    │ a()  │ │ a()  │ │ a()  │ │ a()  │ │ a()  │
    │ main │ │ main │ │ main │ │ main │ │ main │ │ main │
    └──────┘ └──────┘ └──────┘ └──────┘ └──────┘ └──────┘
    call a   a calls b b calls c c returns 3   b returns 5  a returns 6
```

A **traceback** (lecture 1) is a printout of this stack at the moment of an error, from the oldest call
(top) to the line that failed (bottom). Lecture 15 (recursion) relies on this picture.

## 4. Kinds of arguments

```python
def make_order(item, quantity=1, *, gift_wrap=False): ...
```

| Kind | Example in a call | Meaning |
|---|---|---|
| positional | `make_order("book", 2)` | matched to parameters by **position** |
| keyword | `make_order(quantity=2, item="book")` | matched by **name**; order does not matter |
| default | `make_order("book")` | `quantity` not given, so it is 1 |
| keyword-only (after `*`) | `make_order("book", gift_wrap=True)` | must be given by name, never by position |

Keyword arguments make calls readable: `send(email, html=True, retries=3)` explains itself;
`send(email, True, 3)` does not. Positional arguments must come before keyword ones.

**Any number of arguments:**

```python
def average(*numbers):  # *numbers collects any positional arguments into a TUPLE
    return sum(numbers) / len(numbers)


average(4, 8, 6)  # numbers = (4, 8, 6)


def profile(**details):  # **details collects keyword arguments into a DICT
    return details


profile(name="Thandi", city="Cape Town")  # {'name': 'Thandi', 'city': 'Cape Town'}
```

The stars also work the other way round, **unpacking** a sequence or a dictionary into arguments:
`average(*[4, 8, 6])`, `make_order(**{"item": "pen", "quantity": 3})`.

## 5. The mutable default trap

Default values are computed **once, when the `def` line runs**, not at each call. With an unchangeable
default (a number, a string, `None`) that is harmless. With a **list** or **dict**, every call shares the
same object:

```python
def add_item(item, basket=[]):  # ONE list, created when the function is defined
    basket.append(item)
    return basket


add_item("apple")  # ['apple']
add_item("pear")  # ['apple', 'pear']   ← the "new, empty" basket still has the apple!
```

The fix is a standard idiom: use `None` as the default and create the list inside:

```python
def add_item(item, basket=None):
    if basket is None:
        basket = []  # a fresh list on every call that did not pass one
    basket.append(item)
    return basket
```

## 6. Passing a list to a function

A function's parameter is tied to the **same object** as the argument (no copy is made; lecture 9). What
the function then does decides whether the caller notices:

```python
def mutate(items):
    items.append(99)  # changes the shared list: the caller SEES it


def rebind(items):
    items = [1, 2, 3]  # ties the LOCAL name to a new list: the caller sees nothing
```

```text
 caller:  data ──► [5, 6]                        caller:  data ──► [5, 6]
 mutate:  items ─┘   append → [5, 6, 99]         rebind:  items ──► [1, 2, 3]  (new list)
```

Good functions usually **do not change their arguments** unless that is their stated job (like
`list.sort()`); they return a new value instead (like `sorted()`).

## Examples

- [`examples/scope_rooms.py`](examples/scope_rooms.py): local versus global names, the
  `UnboundLocalError`, and the return-instead-of-global fix.
- [`examples/argument_kinds.py`](examples/argument_kinds.py): positional, keyword, default,
  keyword-only, `*args`, `**kwargs` and unpacking.
- [`examples/shared_objects.py`](examples/shared_objects.py): the mutable default trap and its fix, and
  mutating versus rebinding a parameter.

## How to think about it

- **Draw the rooms.** For a confusing function, draw the global room and one room per active call, with
  arrows from names to objects. Most scope surprises disappear.
- **Treat a function like a sealed box**: values in through parameters, results out through `return`. If
  it needs to read or change anything else, ask whether that should be a parameter.
- **Never use a mutable value as a default.** Use `None`.

## Common mistakes

- Using a variable created inside a function from outside it (`NameError`).
- Assigning to a global inside a function without meaning to (`UnboundLocalError`), and "fixing" it with
  `global` instead of passing the value in.
- `def f(items=[])`.
- Expecting `items = something_new` inside a function to change the caller's variable.

## Exercises

1. **Predict.** What does this print, and why? `x = 10` / `def show(): x = 20; print(x)` / `show()` /
   `print(x)`.
2. **Defaults.** `greet(name, greeting="Hello")` returns `"Hello, Thandi!"`; call it with and without a
   greeting, once with keyword arguments in reverse order.
3. **Any number.** `mean(*numbers)` returns the average of any number of arguments; call it with three
   numbers and with an unpacked list.
4. **Keyword collection.** `build_profile(name, **info)` returns a dict with `name` and all extra keyword
   arguments.
5. **Fix the trap.** `def log(message, history=[]):` appends and returns `history`. Show the bug, then fix
   it.
6. **No side effects.** Write `with_bonus(marks, bonus)` that returns a new list with `bonus` added to each
   mark and leaves the original list unchanged; prove it.

Solutions: [`solutions.py`](solutions.py)

## Summary

- Each call has its own frame; names assigned in a function are local to that call.
- Name lookup order: Local, Enclosing, Global, Built-in.
- Assigning inside a function makes the name local (hence `UnboundLocalError`); avoid `global`.
- Calls stack up; a traceback shows the stack.
- Arguments: positional, keyword, defaults, keyword-only after `*`, `*args` (tuple), `**kwargs` (dict).
- Defaults are evaluated once: never use a mutable default; use `None`.
- Parameters share objects with arguments: mutating is visible to the caller, rebinding is not.

## Official documentation

- [The Python Tutorial, 9.2. Python scopes and namespaces](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces)
- [The Python Tutorial, 4.9. More on defining functions](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions)
  (default values, keyword arguments, special parameters, arbitrary argument lists, unpacking)
- [Programming FAQ: why am I getting an UnboundLocalError?](https://docs.python.org/3/faq/programming.html#why-am-i-getting-an-unboundlocalerror-when-the-variable-has-a-value)
- [Programming FAQ: why are default values shared between objects?](https://docs.python.org/3/faq/programming.html#why-are-default-values-shared-between-objects)

[Course index](../../README.md) · Previous: [Lecture 12](../12-functions/README.md) ·
Next: [Lecture 14 · Problem solving and algorithms](../14-problem-solving-and-algorithms/README.md)
