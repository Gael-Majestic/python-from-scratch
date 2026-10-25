# Lecture 20 - solutions to the exercises.
# Run:  python lectures/20-oop-classes-and-objects/solutions.py


# Exercise 1 - Rectangle
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height


print("Exercise 1")
for r in [Rectangle(3, 4), Rectangle(5, 5), Rectangle(10, 2)]:
    print(f"  {r.width} x {r.height}: area {r.area()}, perimeter {r.perimeter()}, square {r.is_square()}")
assert Rectangle(3, 4).area() == 12 and Rectangle(5, 5).is_square()


# Exercise 2 - two independent counters
class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def reset(self):
        self.value = 0


likes, views = Counter(), Counter()
for _ in range(3):
    likes.increment()
for _ in range(10):
    views.increment()
print(f"\nExercise 2: likes {likes.value}, views {views.value}")
views.reset()
print(f"            after views.reset(): likes {likes.value}, views {views.value}")
assert (likes.value, views.value) == (3, 0)


# Exercise 3 - Student
class Student:
    def __init__(self, name):
        self.name = name
        self.marks = []

    def add_mark(self, mark):
        self.marks.append(mark)

    def average(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0


s = Student("Dineo")
print(f"\nExercise 3: average with no marks = {s.average()}")
for m in (70, 80, 93):
    s.add_mark(m)
print(f"            average of {s.marks} = {s.average():.1f}")
assert round(s.average(), 1) == 81.0

# Exercise 4 - design from a description
# Nouns -> classes / attributes, verbs -> methods.
design = {
    "Product": ("name, price, stock", "reduce_stock(quantity)"),
    "Customer": ("name, cart", "add_to_cart(product, quantity), check_out()"),
    "Cart": ("items (product -> quantity)", "add(product, quantity), total()"),
    "Shop": ("products", "find(name)"),
}
print("\nExercise 4")
for cls, (attributes, methods) in design.items():
    print(f"  {cls:<9} has: {attributes:<28} can do: {methods}")


# Exercise 5 - Temperature
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    def is_freezing(self):
        return self.celsius <= 0


t = Temperature(-5)
print(f"\nExercise 5: {t.celsius} C = {t.to_fahrenheit()} F, freezing: {t.is_freezing()}")
assert Temperature(100).to_fahrenheit() == 212 and Temperature(0).is_freezing()


# Exercise 6 - withdrawals that respect the rules
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance:
            raise ValueError(f"insufficient funds: balance {self.balance}, requested {amount}")
        self.balance -= amount


account = BankAccount("Thandi", 300)
print("\nExercise 6")
for amount in [100, 500, -20]:
    try:
        account.withdraw(amount)
        print(f"  withdraw {amount}: OK, balance {account.balance}")
    except ValueError as error:
        print(f"  withdraw {amount}: refused ({error})")
assert account.balance == 200

print("\nAll lecture 20 solutions check out.")
