# Lecture 23 · OOP 4: composition and designing with objects

## In this lecture you will learn

- **composition**: building objects out of other objects ("has-a");
- **delegation**: an object handing work to the objects it contains;
- why experienced programmers say "**prefer composition over inheritance**";
- a handful of **design principles** that keep object-oriented programs easy to change;
- how to design a small system **from requirements to working code**, step by step.

## 1. Composition: objects made of objects

Lecture 22 asked whether a car **is an** engine (no) or **has an** engine (yes). "Has-a" relationships are
expressed by **composition**: one object stores other objects in its attributes.

```python
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
        self.running = False

    def start(self):
        self.running = True
        return f"engine ({self.horsepower} hp) started"


class Car:
    def __init__(self, model, engine):
        self.model = model
        self.engine = engine  # a Car HAS an Engine
        self.wheels = [Wheel() for _ in range(4)]  # and HAS four Wheels

    def start(self):
        return self.engine.start()  # delegation: the car asks its engine to do the work
```

```text
 ┌──────────────────── Car ─────────────────────┐
 │ model:  "Polo"                               │
 │ engine: ──────► ┌─── Engine ───┐             │
 │                 │ horsepower 95│             │
 │                 │ running False│             │
 │                 └──────────────┘             │
 │ wheels: ──────► [Wheel, Wheel, Wheel, Wheel] │
 └──────────────────────────────────────────────┘
   car.start()  ──delegates──►  car.engine.start()
```

You have done this already without the name: a `Student` with a list of marks, a `Playlist` with a list of
songs. Composition simply means an object's attributes can be other objects, including your own classes.

**Delegation** is the pattern in `Car.start`: the outer object does not do the work itself; it forwards the
request to the part that knows how. Each class stays small and focused on its own job.

## 2. Prefer composition over inheritance

Suppose cars can have petrol engines or electric motors, and manual or automatic gearboxes. With inheritance
alone you need a class for every combination:

```text
 inheritance only:                        composition:
   Car                                      Car has an engine and a gearbox:
   ├── PetrolManualCar                        Car(engine=PetrolEngine(), gearbox=Manual())
   ├── PetrolAutomaticCar                     Car(engine=ElectricMotor(), gearbox=Automatic())
   ├── ElectricManualCar                      ... any combination, no new classes
   ├── ElectricAutomaticCar
   └── (add Hybrid: 2 more classes, add CVT gearbox: 3 more...)
```

With composition, `Car` receives *some* engine object and *some* gearbox object. Thanks to polymorphism
(lecture 22), any engine with a `start()` method works. You can even **replace the part at run time**
(`car.engine = ElectricMotor()`), which inheritance cannot do: an object's class is fixed when it is created.

Inheritance is still right for true, stable "is-a" families (shapes, exceptions, employees). But when in doubt,
**compose**: it couples classes less tightly, and the combinations do not multiply.

## 3. Design principles, in plain words

Professional object-oriented design rests on a few ideas. You do not need their formal names yet, but you
should recognise them:

1. **One class, one job** (single responsibility). A `Book` knows about itself; it does not print reports or
   save files. If a class's description needs "and", consider splitting it.
2. **Protect the data** (encapsulation, lecture 21). Objects change their own state through methods that keep
   the rules true.
3. **Tell, don't ask.** Instead of asking an object for its data and deciding outside
   (`if account.balance >= x: account.balance -= x`), **tell** it what to do (`account.withdraw(x)`) and let it
   apply its own rules.
4. **Prefer composition over inheritance** (section 2).
5. **Depend on what objects can do, not on what they are** (polymorphism, lecture 22). Code that calls
   `payment.pay(amount)` works with every payment type, present and future.
6. **Keep it simple.** Do not create classes "for later". Start with the simplest design that works; change it
   when a real need appears. Small classes with clear names beat clever hierarchies.

## 4. Designing a system, step by step

Let us design a small **library system** the way you would in a project.

### Step 1: the requirements

> Members can borrow books and return them. A member may have at most 3 books at a time. A book that is on
> loan cannot be borrowed by someone else. The library can add books, register members, search books by
> title, and list the books currently on loan.

### Step 2: nouns and verbs

- Nouns: library, member, book, loan, title → classes `Library`, `Member`, `Book` (title is an attribute).
- Verbs: borrow, return, add, register, search, list → methods.

### Step 3: who is responsible for what?

| Class | Knows (attributes) | Does (methods) |
|---|---|---|
| `Book` | title, author, borrower (or `None`) | `is_available()` |
| `Member` | name, books currently borrowed | `can_borrow()` |
| `Library` | all books, all members | `add_book()`, `register()`, `lend()`, `take_back()`, `search()`, `on_loan()` |

The rules ("at most 3", "not already on loan") are checked in `Library.lend`, the one place that changes both a
book and a member, so they can never be skipped.

### Step 4: the class diagram

```mermaid
classDiagram
    Library "1" *-- "*" Book : owns
    Library "1" o-- "*" Member : registers
    Member "1" --> "0..3" Book : borrows
    class Book {
        title
        author
        borrower
        is_available()
    }
    class Member {
        name
        books
        can_borrow()
    }
    class Library {
        books
        members
        add_book(book)
        register(member)
        lend(title, member)
        take_back(title, member)
        search(text)
        on_loan()
    }
```

The filled diamond (`*--`) is **composition** in UML: the library owns its books. The hollow diamond (`o--`) is
**aggregation**: the library refers to members who exist independently. The numbers are **multiplicities**: a
member borrows between 0 and 3 books.

### Step 5: what happens during one operation

```mermaid
sequenceDiagram
    participant U as program
    participant L as Library
    participant B as Book
    participant M as Member
    U->>L: lend("Dune", thandi)
    L->>L: find the book titled "Dune"
    L->>B: is_available()?
    B-->>L: True
    L->>M: can_borrow()?
    M-->>L: True (has 1 of 3)
    L->>B: borrower = thandi
    L->>M: books.append(book)
    L-->>U: "Thandi borrowed Dune"
```

### Step 6: code, then a scenario

[`examples/library_system.py`](examples/library_system.py) implements exactly this design and runs a scenario:
borrowing, refusals (book on loan, limit reached), returns and searches, checking the rules after every step.

## Examples

- [`examples/composition_basics.py`](examples/composition_basics.py): a `Car` composed of an engine, a gearbox
  and wheels, delegation, and swapping the engine at run time.
- [`examples/library_system.py`](examples/library_system.py): the library system designed above, from classes to
  a full scenario.
- [`examples/refactor_to_objects.py`](examples/refactor_to_objects.py): a shopping cart written with dictionaries
  and loose functions, rewritten with `Product`, `LineItem` and `Cart` classes; both give the same totals.

## How to think about it

- **Start from responsibilities, not from code**: for each piece of data and each rule, ask "which object
  should own this?".
- **Draw before you type**: a class diagram on paper (boxes, attributes, methods, arrows) takes five minutes and
  saves hours. Then walk through one operation as a sequence diagram.
- **Test the design with scenarios**: "Thandi borrows a book that Ben already has: which object notices, and
  what happens?"
- **A design is never finished**: when a new requirement makes a class awkward, refactor. Small classes with
  clear responsibilities make that easy.

## Common mistakes

- A "god class" that does everything (`LibraryManager` with 40 methods and all the data).
- Classes with only data and all the logic outside them (then the rules can be bypassed again).
- Deep inheritance hierarchies to share a little code; compose instead.
- Rules checked in several places, which drift apart; put each rule in one method.

## Exercises

1. **Computer.** A `Computer` composed of a `Cpu(ghz)`, `Ram(gb)` and `Storage(gb)`, with a `describe()` that
   delegates to each part.
2. **Playlist of songs.** `Song(title, seconds)` and `Playlist` containing songs, with `total_duration()` as
   `"mm:ss"` and `longest()`.
3. **A stack by composition.** A `Stack` class that *contains* a list and offers only `push`, `pop`, `peek` and
   `is_empty` (explain why inheriting from `list` would be worse).
4. **Enrolment.** `Course(name, capacity)` and `Student(name)`, where students enrol in courses and courses
   refuse students once full; a student cannot enrol twice in the same course.
5. **Pluggable discounts.** An `Order` contains `OrderLine`s and a discount object; `NoDiscount`, `PercentOff(10)`
   and `FixedOff(50)` each have `apply(total)`. Swap discounts on the same order.
6. **Design only.** List the classes, their responsibilities and their relationships for a parking garage:
   levels with numbered spaces, cars that enter and leave, a ticket with an entry time, and payment on exit.

Solutions: [`solutions.py`](solutions.py)

## Summary

- Composition ("has-a"): objects store other objects; delegation forwards work to the right part.
- Prefer composition over inheritance for flexibility: combine parts freely, even swap them at run time.
- Principles: one job per class, protect data, tell don't ask, depend on behaviour, keep it simple.
- Design method: requirements → nouns and verbs → responsibilities → class diagram → sequence of one
  operation → code → scenarios.

## Official documentation and further reading

- [The Python Tutorial, 9. Classes](https://docs.python.org/3/tutorial/classes.html)
- [The Zen of Python (PEP 20)](https://peps.python.org/pep-0020/): "Simple is better than complex",
  "Flat is better than nested"
- Gamma, E., Helm, R., Johnson, R. & Vlissides, J. 1994. *Design Patterns: Elements of Reusable
  Object-Oriented Software*. Addison-Wesley. (The source of "favour object composition over class
  inheritance".)

[Course index](../../README.md) · Previous: [Lecture 22](../22-oop-inheritance-and-polymorphism/README.md) ·
Next: [Lecture 24 · Iterators, generators and decorators](../24-iterators-generators-and-decorators/README.md)
