# Lecture 22 - polymorphism with an abstract base class.
# Run:  python lectures/22-oop-inheritance-and-polymorphism/examples/shapes_polymorphism.py

import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """The contract: every shape can give its name, area and perimeter."""

    @abstractmethod
    def area(self): ...

    @abstractmethod
    def perimeter(self): ...

    def name(self):  # a normal method, inherited by every shape
        return type(self).__name__

    def describe(self):  # uses the abstract methods: works for ANY shape
        return f"{self.name():<10} area {self.area():8.2f}   perimeter {self.perimeter():7.2f}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c

    def area(self):
        s = self.perimeter() / 2  # Heron's formula
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c


shapes = [Circle(1), Rectangle(3, 4), Triangle(3, 4, 5)]
print("One loop, no if-statements about types; each shape does its own calculation:")
for shape in shapes:
    print("  " + shape.describe())
print(f"  total area: {sum(s.area() for s in shapes):.2f}")


class Square(Rectangle):  # a new shape, added later
    def __init__(self, side):
        super().__init__(side, side)


shapes.append(Square(2))
print("\nAfter adding a Square class, the SAME loop handles it, unchanged:")
for shape in sorted(shapes, key=lambda s: s.area()):  # polymorphic key, too
    print("  " + shape.describe())

print("\nWhat the abstract base class prevents:")
try:
    Shape()
except TypeError as error:
    print(f"  Shape() -> TypeError: {error}")


class Blob(Shape):  # forgot perimeter()
    def area(self):
        return 1.0


try:
    Blob()
except TypeError as error:
    print(f"  Blob() -> TypeError: {error}")

assert round(Triangle(3, 4, 5).area(), 6) == 6.0 and Square(2).area() == 4
assert sorted(shapes, key=lambda s: s.area())[0].name() == "Circle"
