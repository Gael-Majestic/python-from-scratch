# Lecture 21 · OOP 2: encapsulation, properties and special methods

## In this lecture you will learn

- **encapsulation**: hiding an object's internals and offering a safe interface instead;
- **properties**: attributes that run code when read or written, to compute or validate values;
- **invariants**: rules that must always hold for an object, and how classes protect them;
- the difference between **class attributes** and **instance attributes**;
- **special methods** (`__str__`, `__eq__`, `__add__`, `__lt__`, `__len__`, ...) that make your objects work
  with `print`, `==`, `+`, `sorted` and `len`;
- `@classmethod`, and **dataclasses** that write the boring parts for you.

## 1. Encapsulation: a remote control, not a circuit board

You use a TV through its **remote control**: power, volume, channel. You never touch the circuit board
inside, and you do not need to understand it. The manufacturer can redesign the electronics completely, and
as long as the buttons work the same, nothing changes for you.

```text
            ┌──────────── object ────────────┐
  outside   │   public interface (buttons)   │
  code ───► │   deposit()  withdraw()        │     use THESE
            │   balance (read-only)          │
            │ ┌────────────────────────────┐ │
            │ │ internal details           │ │     do not touch: they can change
            │ │ _balance, _transactions    │ │     without warning
            │ └────────────────────────────┘ │
            └────────────────────────────────┘
```

**Encapsulation** means an object keeps its internal data to itself and offers **methods** to work with it.
The benefits are the ones lecture 20 promised:

- the object can **enforce its rules** (no negative balance), because every change goes through its methods;
- the inside can **change** later (store transactions in a database instead of a list) without breaking the
  code that uses the object.

### Python's conventions: `_name` and `__name`

Python has no `private` keyword. It relies on a **naming convention**:

| Name | Meaning |
|---|---|
| `balance` | public: part of the interface, use it freely |
| `_balance` | internal (one underscore): "please do not use this from outside; it may change" |
| `__balance` | name-mangled (two underscores): Python renames it to `_BankAccount__balance` to avoid clashes in subclasses; rarely needed |

The underscore is a promise between programmers, not a lock: Python's motto is "we are all consenting
adults". In practice, one underscore is what professionals use.

## 2. Properties: attributes with a gatekeeper

Sometimes you want something that **looks** like an attribute (`account.balance`) but **runs code** when it is
read or changed: to compute a value, or to check a new value. That is a **property**:

```python
class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0  # internal storage

    @property
    def balance(self):  # runs on:  account.balance
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount
```

```python
account = BankAccount("Thandi")
account.deposit(500)
account.balance  # 500: reads like an attribute, actually calls the method
account.balance = 1_000_000  # AttributeError: property 'balance' has no setter
```

`balance` is now **read-only** from outside: the only way to change it is through `deposit` and `withdraw`,
which check the rules. A property can also have a **setter** that validates new values:

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius  # goes through the setter below, so it is checked too

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):  # runs on:  t.celsius = value
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):  # a computed value, always up to date
        return self._celsius * 9 / 5 + 32
```

```text
  t.celsius = -300   ──►  gatekeeper (setter) checks the value  ──►  ValueError, nothing stored
  t.celsius = 25     ──►  gatekeeper checks, OK                  ──►  self._celsius = 25
  t.fahrenheit       ──►  computed from _celsius on the spot     ──►  77.0
```

The `@` lines are **decorators** (lecture 24): they turn the function below them into something else, here
a property.

## 3. Invariants

An **invariant** is a rule about an object's data that must **always** be true: a balance is never negative,
a rectangle's sides are positive, a date's month is between 1 and 12. A well-designed class:

1. **establishes** the invariant in `__init__` (rejects bad starting values), and
2. **preserves** it in every method and setter (rejects changes that would break it).

Then every object, at every moment, is valid, and no other code needs to check. That is the real payoff of
encapsulation.

## 4. Class attributes and instance attributes

Attributes set on `self` belong to **one object**. Attributes defined directly in the class body belong to the
**class** and are **shared** by all its objects:

```python
class SavingsAccount:
    interest_rate = 0.05  # class attribute: one value, shared by all accounts
    count = 0  # how many accounts exist

    def __init__(self, owner):
        self.owner = owner  # instance attribute: one per account
        SavingsAccount.count += 1
```

```text
               ┌──────────── class SavingsAccount ─────────────┐
               │  interest_rate = 0.05     count = 2           │  ◄── shared
               └───────────────────────────────────────────────┘
                        ▲                          ▲
                   type │                          │ type
               ┌────────┴────────┐        ┌────────┴────────┐
               │ owner: "Thandi" │        │ owner: "Ben"    │      ◄── one per object
               └─────────────────┘        └─────────────────┘
```

When you read `account.interest_rate`, Python looks in the object first, then in its class. Use class
attributes for values that are truly the same for every object (constants, counters, configuration).

**Trap:** a *mutable* class attribute (a list, a dict) is one object shared by everyone. `class Team:
members = []` followed by `team.members.append(...)` adds the member to **every** team. Create lists in
`__init__` (`self.members = []`) so each object gets its own.

## 5. Special methods: making objects behave like built-ins

Why does `print(account)` show something useless like `<__main__.BankAccount object at 0x0000021F...>`? And
how do `len("abc")`, `a == b` and `a + b` know what to do? Python translates operators and built-in functions
into calls of **special methods** (also called "dunder" methods, for the **d**ouble **under**scores):

| You write | Python calls | Typical use |
|---|---|---|
| `str(x)`, `print(x)`, f-strings | `x.__str__()` | readable text for users |
| `repr(x)`, the REPL, inside lists | `x.__repr__()` | unambiguous text for developers |
| `x == y` | `x.__eq__(y)` | equality by value |
| `x < y` (and `sorted`, `min`, `max`) | `x.__lt__(y)` | ordering |
| `x + y` | `x.__add__(y)` | combining |
| `len(x)` | `x.__len__()` | size |
| `item in x` | `x.__contains__(item)` | membership |
| `for item in x` | `x.__iter__()` | iteration (lecture 24) |

```python
class Money:
    def __init__(self, cents):
        self.cents = cents

    def __repr__(self):
        return f"Money({self.cents})"

    def __str__(self):
        return f"R{self.cents / 100:,.2f}"

    def __eq__(self, other):
        return isinstance(other, Money) and self.cents == other.cents

    def __add__(self, other):
        return Money(self.cents + other.cents)  # returns a NEW object

    def __lt__(self, other):
        return self.cents < other.cents


price = Money(1999) + Money(500)
print(price)  # R24.99         (__str__)
price == Money(2499)  # True           (__eq__)
sorted([Money(300), Money(100)])  # [Money(100), Money(300)]   (__lt__, shown with __repr__)
```

Without `__eq__`, `==` compares **identity** (are these the very same object?), so two `Money(500)` objects
would be "different". Defining these methods lets your classes plug into all of Python's syntax, exactly
like `str`, `list` and `int` do.

## 6. Alternative constructors: `@classmethod`

A `@classmethod` receives the **class** (called `cls`) instead of an object. Its classic use is an
alternative way to create objects:

```python
class Student:
    def __init__(self, name, mark):
        self.name, self.mark = name, mark

    @classmethod
    def from_csv_line(cls, line):  # Student.from_csv_line("Amara,82")
        name, mark = line.split(",")
        return cls(name, int(mark))  # cls(...) is the same as Student(...)
```

(`@staticmethod` makes a plain function that lives inside a class for organisation; it gets neither `self`
nor `cls`.)

## 7. Dataclasses: less boilerplate

Many classes mainly **hold data**. Writing `__init__`, `__repr__` and `__eq__` for each is repetitive. The
standard library's `dataclasses` writes them from a list of fields with types:

```python
from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0  # a default value


p = Product("Kettle", 499.0, 3)
p  # Product(name='Kettle', price=499.0, quantity=3)   (generated __repr__)
p == Product("Kettle", 499.0, 3)  # True                                              (generated __eq__)
```

`@dataclass(order=True)` also generates comparisons (by field order), and `@dataclass(frozen=True)` makes
objects immutable (like tuples, lecture 10). You can still add your own methods to a dataclass.

## Examples

- [`examples/encapsulation.py`](examples/encapsulation.py): a bank account whose balance is read-only, a
  temperature with a validating setter, and what name mangling does.
- [`examples/special_methods.py`](examples/special_methods.py): `Money` and `Playlist` classes that work with
  `print`, `==`, `+`, `sorted`, `len`, `in` and `for`.
- [`examples/class_attributes_and_dataclasses.py`](examples/class_attributes_and_dataclasses.py): shared class
  attributes, the shared-list trap, `@classmethod`, and dataclasses.

## How to think about it

- **Design the interface first**: which operations should users of the class have? Everything else is an
  internal detail with an underscore.
- **Every way of changing the data should check the rules.** If there is a way around the checks, the
  invariant is not protected.
- **Implement special methods when the operation has an obvious meaning** for your class (adding money,
  comparing dates, the length of a playlist). Do not give `+` a surprising meaning.
- **Start with a dataclass** for classes that mostly hold data; add methods as behaviour appears.

## Common mistakes

- In a property, returning `self.balance` instead of `self._balance`: the property calls itself forever
  (`RecursionError`).
- Defining only `__str__` and wondering why lists of objects still print badly (lists use `__repr__`).
- A mutable class attribute (`members = []` in the class body) shared by all objects.
- `__eq__` that crashes when compared with a different type: check `isinstance` first (or return
  `NotImplemented`).

## Exercises

1. **Validated rectangle.** `Rectangle` whose `width` and `height` are properties that reject values ≤ 0, and
   whose `area` is a read-only computed property.
2. **Money.** Complete `Money` with `__sub__`, and `__str__` showing negative amounts as `-R5.00`.
3. **Playlist.** A `Playlist` with `add(song)`, and support for `len(playlist)`, `"song" in playlist` and
   `for song in playlist`.
4. **Employees.** An `Employee` class with a class attribute `raise_rate = 0.05`, a class attribute counting
   employees, and a method `apply_raise()`.
5. **Points.** A `@dataclass(frozen=True, order=True)` `Point(x, y)` with a method `distance_to(other)`. Sort a
   list of points and show that they cannot be changed.
6. **From text.** Give `Product` a `@classmethod` `from_line("Kettle;499.00;3")`.

Solutions: [`solutions.py`](solutions.py)

## Summary

- Encapsulation: keep internals private (`_name`), expose a small, safe interface.
- `@property` makes attribute access run code: read-only values, computed values, validating setters.
- Protect invariants in `__init__` and in every method that changes data.
- Class attributes are shared by all objects; instance attributes (`self.x`) belong to one object.
- Special methods connect your class to Python's syntax: `__str__`, `__repr__`, `__eq__`, `__lt__`, `__add__`,
  `__len__`, `__contains__`, `__iter__`.
- `@classmethod` for alternative constructors; `@dataclass` for data-holding classes.

## Official documentation

- [The Python Tutorial, 9.3.5 and 9.6: class and instance variables, private variables](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables)
- [Built-in functions: `property`](https://docs.python.org/3/library/functions.html#property),
  [`classmethod`](https://docs.python.org/3/library/functions.html#classmethod)
- [Language Reference, 3.3. Special method names](https://docs.python.org/3/reference/datamodel.html#special-method-names)
- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html)

[Course index](../../README.md) · Previous: [Lecture 20](../20-oop-classes-and-objects/README.md) ·
Next: [Lecture 22 · OOP 3: inheritance and polymorphism](../22-oop-inheritance-and-polymorphism/README.md)
