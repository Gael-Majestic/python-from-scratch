# Lecture 20 · Object-oriented programming 1: classes and objects

This is the first of four lectures on **object-oriented programming** (OOP). Take them slowly: OOP is a new
way of *thinking* about programs, not just new syntax. This lecture answers three questions: what problem
does OOP solve, what are classes and objects, and what on earth is `self`?

## In this lecture you will learn

- the problem that objects solve, shown with code you can already write;
- the difference between a **class** (a blueprint) and an **object** (a thing built from it);
- how to write a class with `__init__`, **attributes** and **methods**;
- exactly what **`self`** is, with a picture of memory;
- that you have been using objects since lecture 1;
- how to go from a problem description to classes.

## 1. The problem: data and behaviour that belong together

Suppose a program manages bank accounts. With what you know so far, an account would be a dictionary, and
the operations would be separate functions:

```python
account = {"owner": "Thandi", "balance": 0}


def deposit(account, amount):
    if amount <= 0:
        raise ValueError("deposit must be positive")
    account["balance"] += amount


deposit(account, 500)
```

This works, but look at the weaknesses:

- **Nothing protects the data.** Any line anywhere can write `account["balance"] = -1_000_000`, skipping
  every rule in `deposit`.
- **The data and the code that understands it are separated.** The rules about accounts are scattered over
  many functions, possibly in many files; nothing says "these functions are the account's operations".
- **Every function needs the dictionary passed in**, and nothing checks that you passed an account and not,
  say, a student dictionary that also happens to have a `"balance"` key.
- **Typos create silent bugs**: `account["balanse"] += 50` creates a new key instead of failing.

Object-oriented programming fixes this by **bundling the data and the functions that work on it into one
unit: an object**.

```text
   BEFORE: separate pieces                      AFTER: one object

   data:      {"owner": ..., "balance": ...}     ┌─────────── account ───────────┐
   functions: deposit(account, amount)           │ data:     owner, balance      │
              withdraw(account, amount)          │ behaviour: deposit, withdraw, │
              statement(account)                 │            statement          │
   (anyone can change the data directly)         └───────────────────────────────┘
                                                  (the object's own methods enforce the rules)
```

## 2. Class and object: blueprint and house

A **class** is a **blueprint**: it describes what every object of that kind *has* (data) and *can do*
(behaviour). An **object** (also called an **instance**) is one concrete thing built from the blueprint,
with its own data.

```text
              CLASS  (one blueprint)
          ┌───────────────────────────┐
          │       BankAccount         │
          │  has:    owner, balance   │
          │  can do: deposit,         │
          │          withdraw         │
          └─────────────┬─────────────┘
                        │  build objects ("instantiate")
        ┌───────────────┼───────────────┐
        ▼               ▼               ▼
 ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
 │ owner:      │ │ owner:      │ │ owner:      │      OBJECTS (many houses from one blueprint),
 │  "Thandi"   │ │  "Ben"      │ │  "Chen"     │      each with its OWN data
 │ balance: 500│ │ balance: 0  │ │ balance: 75 │
 └─────────────┘ └─────────────┘ └─────────────┘
```

Other analogies that may help: a **cookie cutter** (class) and the **cookies** (objects); the **idea** of a
car and the actual cars in a car park, each with its own colour and mileage; a **form template** and the
filled-in forms.

## 3. Writing a class

```python
class BankAccount:
    """A bank account with an owner and a balance."""

    def __init__(self, owner, balance=0):
        self.owner = owner  # attribute: data stored IN the object
        self.balance = balance

    def deposit(self, amount):  # method: a function that belongs to the class
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def describe(self):
        return f"{self.owner}: R{self.balance:,.2f}"
```

And using it:

```python
thandi = BankAccount("Thandi")  # create an object: calls __init__
ben = BankAccount("Ben", 250)

thandi.deposit(500)  # call a method on an object
print(thandi.describe())  # Thandi: R500.00
print(ben.balance)  # 250 -- read an attribute
```

The vocabulary:

| Term | Meaning | In the example |
|---|---|---|
| **class** | the blueprint, defined with `class Name:` | `BankAccount` |
| **object / instance** | one thing made from the class | `thandi`, `ben` |
| **instantiate** | create an object by calling the class like a function | `BankAccount("Ben", 250)` |
| **attribute** | a piece of data stored in an object | `thandi.owner`, `thandi.balance` |
| **method** | a function defined in a class, called on an object | `thandi.deposit(500)` |
| **`__init__`** | the special method that sets up a new object (the "constructor") | runs on `BankAccount(...)` |
| **`self`** | inside a method, the object the method was called on | see below |

Class names use `CapitalisedWords` (PEP 8): `BankAccount`, `Student`, `ShoppingCart`.

### What happens when you create an object

`BankAccount("Ben", 250)` does two things:

1. Python creates a new, **empty** object of type `BankAccount`.
2. It calls `__init__(that_new_object, "Ben", 250)`, so `self` is the new object, and `self.owner = owner`
   stores `"Ben"` **inside** it. Then the finished object is returned and tied to the name `ben`.

`__init__` does not create the object; it **initialises** it (fills in its starting data). It never returns
anything.

## 4. What is `self`?

This is the question everyone asks. The answer is short: **`self` is the object the method was called on.**

When you write

```python
thandi.deposit(500)
```

Python actually runs

```python
BankAccount.deposit(thandi, 500)
```

It looks up `deposit` in the object's class, and passes **the object itself** as the first argument. That
first parameter is called `self` by convention:

```text
   thandi.deposit(500)
     │              │
     │              └──────────────────┐
     ▼                                 ▼
   def deposit(self,               amount):
                 ▲
                 └── self IS thandi during this call, so self.balance means thandi.balance
```

So inside `deposit`, `self.balance += amount` changes **Thandi's** balance. When you then call
`ben.deposit(100)`, the very same method code runs with `self` tied to `ben`, and changes **Ben's** balance.
One method, many objects: `self` tells the method which object's data to use.

Here is the full picture of memory after `thandi = BankAccount("Thandi")`, `ben = BankAccount("Ben", 250)`
and `thandi.deposit(500)`:

```text
 names                objects                               the class
 ─────                ───────                               ─────────
               ┌────────────────────────┐
 thandi ─────► │ BankAccount object     │──── type ───┐
               │   owner   ─► "Thandi"  │             │    ┌───────────────────────────┐
               │   balance ─► 500       │             ├──► │ class BankAccount         │
               └────────────────────────┘             │    │   __init__(self, ...)     │
               ┌────────────────────────┐             │    │   deposit(self, amount)   │
 ben ────────► │ BankAccount object     │──── type ───┘    │   describe(self)          │
               │   owner   ─► "Ben"     │                  └───────────────────────────┘
               │   balance ─► 250       │
               └────────────────────────┘
   each object stores its OWN data         the methods are stored ONCE, in the class,
                                           and shared by every object
```

Two rules follow from this picture:

- **Data lives in each object** (`self.balance`), so objects never interfere with each other.
- **Methods live in the class**, written once, and work for every object because `self` is passed in.

Forgetting `self` is the classic mistake: writing `balance += amount` inside a method refers to a local
variable `balance` (lecture 13), not the object's attribute; and defining `def deposit(amount):` without
`self` gives `TypeError: deposit() takes 1 positional argument but 2 were given` (the object was passed
as an extra argument).

## 5. You have been using objects all along

Every value in Python is an object, and every type is a class:

```python
>>> type("hello")
<class 'str'>
>>> "hello".upper()            # a method call: str.upper("hello")
'HELLO'
>>> marks = [67, 82]
>>> marks.append(91)           # list.append(marks, 91): self is the list
>>> type(marks)
<class 'list'>
```

`"hello"` is an instance of the class `str`, with data (the characters) and methods (`upper`, `split`,
...). `marks` is an instance of `list`. When you wrote `marks.append(91)` in lecture 9, you were calling a
method, and `marks` was `self`. Writing your own classes means creating new types that work the same way.

## 6. From a problem description to classes

A simple, effective technique for designing: in a description of the problem, **nouns** are candidate
**classes** or attributes, **verbs** are candidate **methods**.

> "A **library** has **books** and **members**. A member can **borrow** a book and **return** it. A book
> has a **title**, an **author** and is either **available** or on loan. The library can **search** for
> books by title."

```mermaid
classDiagram
    class Book {
        title
        author
        available
    }
    class Member {
        name
        borrowed_books
        borrow(book)
        give_back(book)
    }
    class Library {
        books
        members
        add_book(book)
        search(title)
    }
    Library "1" --> "*" Book : has
    Library "1" --> "*" Member : has
    Member "1" --> "*" Book : borrows
```

This is a **class diagram** (UML): each box is a class with its attributes and methods; the arrows show how
objects relate. You will build systems like this in lectures 22 and 23.

## Examples

- [`examples/why_objects.py`](examples/why_objects.py): the same bank account as a dict with functions and as
  a class, and what each allows.
- [`examples/self_explained.py`](examples/self_explained.py): proves that `obj.method()` is
  `Class.method(obj)`, that `self` is the same object as the caller's variable, and that objects keep
  separate data.
- [`examples/everything_is_an_object.py`](examples/everything_is_an_object.py): `str`, `list` and `int` as
  classes, and a list of your own objects handled in a loop.

## How to think about it

- **A class answers two questions: "what does each one *have*?" (attributes, set in `__init__`) and "what
  can each one *do*?" (methods).**
- **Read `self.` as "this object's"**: `self.balance` is "this account's balance".
- **One class, many objects.** If you need several things of the same kind, each with its own data, that is
  a class.
- **Not everything needs a class.** A small calculation is a function. Use a class when data and behaviour
  belong together and you have several objects of that kind, or when rules must protect the data.

## Common mistakes

- Forgetting `self` as the first parameter of a method (`TypeError: ... takes 1 positional argument but 2
  were given`).
- Writing `balance` instead of `self.balance` inside a method.
- Calling a method on the class without an object: `BankAccount.describe()` (missing `self`).
- Misspelling `__init__` (`__int__`, `_init_`): Python silently does not call it, and attributes are missing.
- Forgetting the brackets when creating an object: `a = BankAccount` is the class itself, not an object.

## Exercises

1. **Rectangle.** A class `Rectangle(width, height)` with methods `area()`, `perimeter()` and `is_square()`.
   Create three rectangles and print their areas.
2. **Click counter.** A class `Counter` with `increment()`, `reset()` and an attribute `value` starting at 0.
   Show that two counters count independently.
3. **Student.** `Student(name)` with `add_mark(mark)` and `average()` (0 when there are no marks yet).
4. **Design.** From this description, list the classes, their attributes and their methods: *"A shop sells
   products. Each product has a name, a price and a quantity in stock. A customer has a name and a cart. A
   customer can add a product to the cart and check out, which reduces the stock."*
5. **Temperature.** `Temperature(celsius)` with methods `to_fahrenheit()` and `is_freezing()`.
6. **Safe withdrawals.** Add `withdraw(amount)` to `BankAccount` that raises `ValueError` if the amount is
   not positive or larger than the balance.

Solutions: [`solutions.py`](solutions.py)

## Summary

- OOP bundles **data** and the **behaviour** that works on it into **objects**.
- A **class** is a blueprint; **objects** (instances) are built from it, each with its own data.
- `__init__(self, ...)` initialises a new object; `self.attribute = value` stores data in it.
- Methods are functions in a class; `obj.method(x)` runs `Class.method(obj, x)`, so **`self` is the object**.
- Data lives in each object; methods live once in the class.
- Every Python value is an object; `str`, `list`, `int` are classes.

## Official documentation

- [The Python Tutorial, 9. Classes](https://docs.python.org/3/tutorial/classes.html), especially
  9.3 "A first look at classes" and 9.4 "Random remarks" (about `self`)
- [Programming FAQ: why must 'self' be used explicitly?](https://docs.python.org/3/faq/design.html#why-must-self-be-used-explicitly-in-method-definitions-and-calls)
- [PEP 8: class names](https://peps.python.org/pep-0008/#class-names)

[Course index](../../README.md) · Previous: [Lecture 19](../19-modules-and-the-standard-library/README.md) ·
Next: [Lecture 21 · OOP 2: encapsulation and special methods](../21-oop-encapsulation-and-special-methods/README.md)
