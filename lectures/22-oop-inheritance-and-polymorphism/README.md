# Lecture 22 · OOP 3: inheritance and polymorphism

## In this lecture you will learn

- **inheritance**: building a new class on top of an existing one, to reuse and specialise it;
- how Python **finds a method** when classes inherit from each other;
- `super()`, **overriding** and **extending** methods;
- **polymorphism**: one piece of code that works with many kinds of objects;
- **abstract base classes** and **duck typing**;
- the "is-a" test, and when **not** to use inheritance.

## 1. The problem: similar classes, repeated code

A company has employees. Managers are employees with a team; interns are employees with an end date. Writing
three unrelated classes would copy the name, salary and payslip code three times, and every fix would have to
be made three times.

**Inheritance** lets a new class (the **child**, **subclass**) start from an existing class (the **parent**,
**base class**, **superclass**): the child gets everything the parent has, and adds or changes only what is
different.

```mermaid
classDiagram
    Employee <|-- Manager
    Employee <|-- Intern
    class Employee {
        name
        salary
        describe()
        monthly_pay()
    }
    class Manager {
        team
        add_to_team(employee)
        describe()
    }
    class Intern {
        end_date
        describe()
        monthly_pay()
    }
```

The arrow with the hollow head means "**is a**": a `Manager` **is an** `Employee`, an `Intern` **is an**
`Employee`. Everything true of every employee is written once, in `Employee`.

## 2. Writing a subclass

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def monthly_pay(self):
        return round(self.salary / 12, 2)

    def describe(self):
        return f"{self.name}, employee"


class Manager(Employee):  # Manager inherits from Employee
    def __init__(self, name, salary):
        super().__init__(name, salary)  # let Employee set up name and salary
        self.team = []  # then add what is new

    def add_to_team(self, employee):  # a new method: only managers have it
        self.team.append(employee)

    def describe(self):  # OVERRIDE: replaces Employee.describe for managers
        return f"{self.name}, manager of {len(self.team)}"
```

```python
boss = Manager("Thandi", 900_000)
boss.monthly_pay()  # 75000.0  -- inherited from Employee, not written in Manager
boss.describe()  # 'Thandi, manager of 0'  -- Manager's own version
```

### `super().__init__(...)`: building on the parent

The child's `__init__` replaces the parent's. To still get the parent's setup, call it explicitly with
`super()`, which means "the parent class":

```text
 Manager("Thandi", 900_000)
   └─ Manager.__init__(self, "Thandi", 900_000)
        ├─ super().__init__("Thandi", 900_000)   → Employee.__init__ sets self.name, self.salary
        └─ self.team = []                         → the Manager part
   result: one object with name, salary AND team
```

Forget the `super().__init__` call and the object has `team` but no `name` or `salary`, and the first inherited
method that uses them fails with `AttributeError`.

## 3. How Python finds a method

When you call `boss.describe()`, Python searches in a fixed order and uses the **first** match:

```text
   boss.describe()            boss.monthly_pay()
        │                            │
        ▼                            ▼
   1. the object itself       1. the object itself        (attributes stored in it)
   2. class Manager  ✓ found  2. class Manager            (not here)
                              3. class Employee  ✓ found  (inherited)
                              4. class object             (Python's root class of everything)
```

This order is the **method resolution order** (`Manager.__mro__` shows it). It explains everything about
inheritance:

- **inherited** methods are found further up the chain;
- an **overriding** method is found first, so the parent's version is hidden for that class;
- every class ultimately inherits from `object`, which provides defaults such as `__str__` and `__eq__`.

### Extending instead of replacing

An overriding method can call the parent's version and add to it:

```python
class Intern(Employee):
    def __init__(self, name, salary, end_date):
        super().__init__(name, salary)
        self.end_date = end_date

    def describe(self):
        return super().describe() + f" (intern until {self.end_date})"  # parent's text, extended
```

## 4. Polymorphism: one call, many behaviours

**Polymorphism** ("many forms") means that the same method call does the right thing for each kind of object.
The code that makes the call does not need to know which kind it has:

```python
shapes = [Circle(1), Rectangle(3, 4), Triangle(3, 4, 5)]
for shape in shapes:
    print(shape.name(), shape.area())  # each shape computes its OWN area
total = sum(shape.area() for shape in shapes)
```

```text
                      shape.area()
            ┌──────────────┼──────────────┐
            ▼              ▼              ▼
     Circle.area     Rectangle.area   Triangle.area
     pi * r * r      w * h            Heron's formula
```

The loop has **no `if`** testing the type of shape. Add a `Hexagon` class with its own `area()` later, and the
loop works with it **without changing a single line**. Compare with the alternative, a function full of
`if kind == "circle": ... elif kind == "rectangle": ...` that must be edited (and re-tested) for every new
shape. Polymorphism is how large programs stay open to new cases without rewriting old code.

You have used polymorphism since lecture 3: `+` adds numbers but joins strings and lists; `len()` works on
strings, lists and dicts. Each type provides its own version of the operation (lecture 21's special methods).

## 5. Abstract base classes

`Shape` itself is not a real shape: what would the area of "a shape" be? It exists to say "**every shape must
have `area()` and `name()`**". An **abstract base class** makes that a rule that Python enforces:

```python
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        """Every shape must implement this."""


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2
```

- `Shape()` raises `TypeError: Can't instantiate abstract class Shape`.
- A subclass that forgets to implement `area` cannot be instantiated either: the mistake shows up at once,
  not later when `area()` is finally called.

The abstract class is a **contract**: code written against `Shape` can rely on every shape having `area()`.

## 6. Duck typing

> "If it walks like a duck and quacks like a duck, then it is a duck."

Python does not require a common parent class for polymorphism. Any object that has the methods a piece of
code calls will work:

```python
def checkout(payment, amount):
    return payment.pay(amount)  # works with ANY object that has a pay() method


checkout(CardPayment("4539..."), 100)
checkout(MobileMoney("082 555 0101"), 100)
```

This is **duck typing**: what matters is what an object **can do**, not what it **is**. Abstract base classes
make the expected methods explicit and checked; duck typing keeps things light. Both are common in Python.

## 7. When to inherit, and when not to

Inheritance is powerful and easy to overuse. Use it only when the **"is-a" test** passes, *always*:

- A `Manager` **is an** `Employee` ✓ (everything true of employees is true of managers).
- A `Car` **is a** `Vehicle` ✓.
- A `Car` **is an** `Engine` ✗: a car **has an** engine. That is **composition** (lecture 23).
- A `Stack` **is a** `list`? ✗ A stack should not allow inserting in the middle, which a list does. Inheriting
  would give the stack methods that break its rules.

Signs of a bad inheritance: the child overrides a method to "disable" it; the hierarchy is more than two or
three levels deep; you inherit only to reuse a couple of methods. In those cases, prefer an object **having**
another object (composition), the topic of the next lecture.

## Examples

- [`examples/inheritance_basics.py`](examples/inheritance_basics.py): `Employee`, `Manager` and `Intern`, with
  inherited, overridden and extended methods, `super()`, and the method resolution order.
- [`examples/shapes_polymorphism.py`](examples/shapes_polymorphism.py): an abstract `Shape` with three
  subclasses, one loop for all, and what the abstract class prevents.
- [`examples/duck_typing.py`](examples/duck_typing.py): payment classes with no common parent used by one
  `checkout` function, and the polymorphism built into Python's own types.

## How to think about it

- **Put what is common in the parent, what is different in the children.** If you copy a method into two
  subclasses, it probably belongs in the parent.
- **Write code against the general type** (`for shape in shapes: shape.area()`), never `if type(x) is Circle`.
  If you find yourself testing types, a method is missing in the classes.
- **Say the sentence**: "a ___ is a ___". If it sounds wrong ("a car is an engine"), do not inherit.

## Common mistakes

- Forgetting `super().__init__(...)` in the child's `__init__` (missing attributes).
- Misspelling the overriding method's name (`descibe`): the parent's version silently keeps running.
- Long `if isinstance(...)` chains instead of polymorphism.
- Inheriting for "has-a" relationships.

## Exercises

1. **Animals.** `Animal(name)` with `speak()` returning `"..."`; `Dog` and `Cat` override it. Loop over a list of
   animals and print what each says.
2. **Vehicles.** `Vehicle(make, wheels)` and `Truck(make, load_capacity)` that calls `super().__init__` with 6
   wheels and extends `describe()`.
3. **Notifications.** An abstract `Notification` with `send(message)`; `EmailNotification` and
   `SmsNotification` implement it (return a string). Show that a subclass missing `send` cannot be created.
4. **Accounts.** `Account(owner, balance)` with `withdraw`; `SavingsAccount` adds `add_interest(rate)`;
   `ChequeAccount(owner, balance, overdraft)` overrides `withdraw` to allow going negative down to `-overdraft`.
5. **Area report.** Add a `Square` to the shapes example (inherit from `Rectangle`), and print a report of all
   shapes sorted by area, without changing the report code.
6. **Is-a or has-a?** For each pair, choose inheritance or composition: Student/Person, Library/Book,
   Circle/Shape, Car/Wheel, Admin/User, Playlist/Song.

Solutions: [`solutions.py`](solutions.py)

## Summary

- `class Child(Parent):` inherits everything; add new attributes and methods, override what differs.
- `super().__init__(...)` runs the parent's setup; `super().method()` extends a parent's method.
- Method lookup: object → class → parents → `object`; the first match wins.
- Polymorphism: the same call works on many types; adding a type needs no change to code that uses it.
- Abstract base classes (`ABC`, `@abstractmethod`) enforce a contract; duck typing relies on methods only.
- Inherit only for true "is-a" relationships; otherwise compose.

## Official documentation

- [The Python Tutorial, 9.5. Inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [Built-in functions: `super`](https://docs.python.org/3/library/functions.html#super),
  [`isinstance`](https://docs.python.org/3/library/functions.html#isinstance),
  [`issubclass`](https://docs.python.org/3/library/functions.html#issubclass)
- [`abc`: abstract base classes](https://docs.python.org/3/library/abc.html)
- [Glossary: duck-typing](https://docs.python.org/3/glossary.html#term-duck-typing)
- [The Python 2.3 method resolution order](https://docs.python.org/3/howto/mro.html) (advanced)

[Course index](../../README.md) · Previous: [Lecture 21](../21-oop-encapsulation-and-special-methods/README.md) ·
Next: [Lecture 23 · OOP 4: composition and design](../23-oop-composition-and-design/README.md)
