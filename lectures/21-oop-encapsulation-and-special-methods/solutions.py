# Lecture 21 - solutions to the exercises.
# Run:  python lectures/21-oop-encapsulation-and-special-methods/solutions.py

import math
from dataclasses import FrozenInstanceError, dataclass


# Exercise 1 - validated rectangle
class Rectangle:
    def __init__(self, width, height):
        self.width = width  # both go through the setters below
        self.height = height

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError("width must be positive")
        self._width = value

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("height must be positive")
        self._height = value

    @property
    def area(self):  # read-only: no setter
        return self._width * self._height


r = Rectangle(3, 4)
r.width = 5
print(f"Exercise 1: area {r.area}")
for action in (lambda: setattr(r, "height", 0), lambda: setattr(r, "area", 99)):
    try:
        action()
    except (ValueError, AttributeError) as error:
        print(f"  refused: {type(error).__name__}: {error}")
assert r.area == 20


# Exercise 2 - Money with subtraction and negative amounts
class Money:
    def __init__(self, cents):
        self.cents = cents

    def __add__(self, other):
        return Money(self.cents + other.cents)

    def __sub__(self, other):
        return Money(self.cents - other.cents)

    def __eq__(self, other):
        return isinstance(other, Money) and self.cents == other.cents

    def __str__(self):
        sign = "-" if self.cents < 0 else ""
        return f"{sign}R{abs(self.cents) / 100:,.2f}"


print(f"Exercise 2: {Money(1000) - Money(1500)}, {Money(250) + Money(1)}")
assert str(Money(1000) - Money(1500)) == "-R5.00" and Money(5) - Money(2) == Money(3)


# Exercise 3 - Playlist
class Playlist:
    def __init__(self):
        self._songs = []

    def add(self, song):
        self._songs.append(song)

    def __len__(self):
        return len(self._songs)

    def __contains__(self, song):
        return song in self._songs

    def __iter__(self):
        return iter(self._songs)


playlist = Playlist()
for song in ["Song A", "Song B"]:
    playlist.add(song)
print(f"Exercise 3: {len(playlist)} songs, 'Song B' in it: {'Song B' in playlist}, all: {list(playlist)}")
assert len(playlist) == 2 and "Song B" in playlist


# Exercise 4 - class attributes
class Employee:
    raise_rate = 0.05
    count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.count += 1

    def apply_raise(self):
        self.salary = round(self.salary * (1 + self.raise_rate), 2)


staff = [Employee("Amara", 30000), Employee("Ben", 42000)]
Employee.raise_rate = 0.10  # one change for everyone
for e in staff:
    e.apply_raise()
print(f"Exercise 4: {Employee.count} employees, salaries {[e.salary for e in staff]}")
assert Employee.count == 2 and staff[0].salary == 33000.0


# Exercise 5 - frozen, ordered dataclass
@dataclass(frozen=True, order=True)
class Point:
    x: float
    y: float

    def distance_to(self, other):
        return math.dist((self.x, self.y), (other.x, other.y))


points = [Point(3, 4), Point(0, 0), Point(1, 9)]
print(f"Exercise 5: sorted {sorted(points)}, distance {Point(0, 0).distance_to(Point(3, 4))}")
try:
    points[0].x = 7
except FrozenInstanceError:
    print("  points cannot be changed (frozen)")
assert sorted(points)[0] == Point(0, 0) and Point(0, 0).distance_to(Point(3, 4)) == 5


# Exercise 6 - classmethod
@dataclass
class Product:
    name: str
    price: float
    quantity: int

    @classmethod
    def from_line(cls, line):
        name, price, quantity = line.split(";")
        return cls(name, float(price), int(quantity))


p = Product.from_line("Kettle;499.00;3")
print(f"Exercise 6: {p}")
assert p == Product("Kettle", 499.0, 3)

print("\nAll lecture 21 solutions check out.")
