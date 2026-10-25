# Lecture 23 - solutions to the exercises.
# Run:  python lectures/23-oop-composition-and-design/solutions.py


# Exercise 1 - a computer composed of parts, with delegation
class Cpu:
    def __init__(self, ghz):
        self.ghz = ghz

    def describe(self):
        return f"{self.ghz} GHz CPU"


class Ram:
    def __init__(self, gb):
        self.gb = gb

    def describe(self):
        return f"{self.gb} GB RAM"


class Storage:
    def __init__(self, gb):
        self.gb = gb

    def describe(self):
        return f"{self.gb} GB SSD"


class Computer:
    def __init__(self, cpu, ram, storage):
        self.parts = [cpu, ram, storage]

    def describe(self):
        return ", ".join(part.describe() for part in self.parts)  # each part describes itself


laptop = Computer(Cpu(3.2), Ram(16), Storage(512))
print(f"Exercise 1: {laptop.describe()}")
assert laptop.describe() == "3.2 GHz CPU, 16 GB RAM, 512 GB SSD"


# Exercise 2 - playlist of songs
class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds


class Playlist:
    def __init__(self, songs=None):
        self.songs = list(songs or [])

    def total_duration(self):
        total = sum(song.seconds for song in self.songs)
        return f"{total // 60}:{total % 60:02d}"

    def longest(self):
        return max(self.songs, key=lambda s: s.seconds).title


mix = Playlist([Song("Pata Pata", 172), Song("Africa", 295), Song("Jerusalema", 342)])
print(f"Exercise 2: {mix.total_duration()} in total, longest: {mix.longest()}")
assert mix.total_duration() == "13:29" and mix.longest() == "Jerusalema"


# Exercise 3 - a stack that CONTAINS a list
# Inheriting from list would also give insert(), sort(), slicing assignment... operations that break
# "last in, first out". Composition exposes only what a stack should do.
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self):
        return self._items[-1]

    def is_empty(self):
        return not self._items


s = Stack()
for item in ["a", "b", "c"]:
    s.push(item)
print(f"Exercise 3: pop -> {s.pop()}, peek -> {s.peek()}, has insert(): {hasattr(s, 'insert')}")
assert s.pop() == "b" and not s.is_empty() and not hasattr(s, "insert")


# Exercise 4 - enrolment with capacity
class Course:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.students = []

    def enrol(self, student):
        if student in self.students:
            raise ValueError(f"{student.name} is already in {self.name}")
        if len(self.students) >= self.capacity:
            raise ValueError(f"{self.name} is full")
        self.students.append(student)
        student.courses.append(self)


class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []


python = Course("Python", capacity=2)
amara, ben, chen = Student("Amara"), Student("Ben"), Student("Chen")
print("Exercise 4")
for student in [amara, ben, amara, chen]:
    try:
        python.enrol(student)
        print(f"  {student.name} enrolled")
    except ValueError as error:
        print(f"  refused: {error}")
assert [s.name for s in python.students] == ["Amara", "Ben"] and amara.courses == [python]


# Exercise 5 - pluggable discount objects
class NoDiscount:
    def apply(self, total):
        return total


class PercentOff:
    def __init__(self, percent):
        self.percent = percent

    def apply(self, total):
        return total * (1 - self.percent / 100)


class FixedOff:
    def __init__(self, amount):
        self.amount = amount

    def apply(self, total):
        return max(total - self.amount, 0)


class OrderLine:
    def __init__(self, item, price, quantity):
        self.item, self.price, self.quantity = item, price, quantity


class Order:
    def __init__(self, lines, discount=None):
        self.lines = lines
        self.discount = discount or NoDiscount()

    def total(self):
        subtotal = sum(line.price * line.quantity for line in self.lines)
        return round(self.discount.apply(subtotal), 2)  # delegation to the discount object


order = Order([OrderLine("book", 250, 2), OrderLine("pen", 15, 4)])
print("Exercise 5")
results = []
for discount in [NoDiscount(), PercentOff(10), FixedOff(50)]:
    order.discount = discount  # swap the behaviour on the same order
    results.append(order.total())
    print(f"  {type(discount).__name__:<11} -> R{order.total():.2f}")
assert results == [560, 504.0, 510]

# Exercise 6 - design of a parking garage (no code: the design is the answer)
design = """
  Garage       has Levels; issues Tickets on entry; finds a free Space; takes Payment on exit
  Level        has a number and many Spaces; knows which spaces are free
  Space        has a number and a size; holds at most one Car (or None)
  Car          has a registration number and a size
  Ticket       has the Car, the Space and an entry time; computes the fee from the exit time
  Payment      has an amount and a method (card, cash) - polymorphic: CardPayment, CashPayment
  Relationships: Garage *-- Level *-- Space (composition); Space o-- Car (aggregation);
                 Ticket --> Car, Ticket --> Space; Garage creates Tickets and Payments
"""
print("Exercise 6" + design)

print("All lecture 23 solutions check out.")
