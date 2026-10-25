# Lecture 22 - solutions to the exercises.
# Run:  python lectures/22-oop-inheritance-and-polymorphism/solutions.py

from abc import ABC, abstractmethod


# Exercise 1 - animals
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


print("Exercise 1")
sounds = []
for animal in [Dog("Rex"), Cat("Tom"), Animal("Fish")]:
    sounds.append(animal.speak())
    print(f"  {animal.name} says {animal.speak()}")
assert sounds == ["Woof", "Meow", "..."]


# Exercise 2 - vehicles
class Vehicle:
    def __init__(self, make, wheels):
        self.make = make
        self.wheels = wheels

    def describe(self):
        return f"{self.make} with {self.wheels} wheels"


class Truck(Vehicle):
    def __init__(self, make, load_capacity):
        super().__init__(make, 6)
        self.load_capacity = load_capacity

    def describe(self):
        return super().describe() + f", carries {self.load_capacity} t"


print(f"\nExercise 2: {Truck('Volvo', 18).describe()}")
assert Truck("Volvo", 18).describe() == "Volvo with 6 wheels, carries 18 t"


# Exercise 3 - abstract notifications
class Notification(ABC):
    @abstractmethod
    def send(self, message): ...


class EmailNotification(Notification):
    def __init__(self, address):
        self.address = address

    def send(self, message):
        return f"email to {self.address}: {message}"


class SmsNotification(Notification):
    def __init__(self, number):
        self.number = number

    def send(self, message):
        return f"SMS to {self.number}: {message[:20]}"


class PushNotification(Notification):  # forgot send()
    pass


print("\nExercise 3")
for channel in [EmailNotification("thandi@example.com"), SmsNotification("082 555 0101")]:
    print(f"  {channel.send('Your order has been shipped')}")
try:
    PushNotification()
except TypeError as error:
    print(f"  PushNotification() -> TypeError: {error}")


# Exercise 4 - accounts
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount


class SavingsAccount(Account):
    def add_interest(self, rate):
        self.balance = round(self.balance * (1 + rate), 2)


class ChequeAccount(Account):
    def __init__(self, owner, balance=0, overdraft=0):
        super().__init__(owner, balance)
        self.overdraft = overdraft

    def withdraw(self, amount):  # overridden: may go negative, down to -overdraft
        if self.balance - amount < -self.overdraft:
            raise ValueError("overdraft limit reached")
        self.balance -= amount


savings = SavingsAccount("Amara", 1000)
savings.add_interest(0.05)
cheque = ChequeAccount("Ben", 100, overdraft=500)
cheque.withdraw(400)
print(f"\nExercise 4: savings {savings.balance}, cheque {cheque.balance}")
try:
    cheque.withdraw(300)
except ValueError as error:
    print(f"  cheque.withdraw(300) -> {error}")
assert savings.balance == 1050.0 and cheque.balance == -300


# Exercise 5 - shapes with a Square, report code unchanged
class Shape(ABC):
    @abstractmethod
    def area(self): ...


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)


def report(shapes):  # written once, works for any Shape
    return [f"{type(s).__name__} {s.area()}" for s in sorted(shapes, key=lambda s: s.area())]


print(f"\nExercise 5: {report([Rectangle(3, 4), Square(2), Rectangle(1, 1)])}")
assert report([Rectangle(3, 4), Square(2)]) == ["Square 4", "Rectangle 12"]

# Exercise 6 - is-a or has-a
answers = {
    "Student / Person": "inheritance: a student IS A person",
    "Library / Book": "composition: a library HAS books",
    "Circle / Shape": "inheritance: a circle IS A shape",
    "Car / Wheel": "composition: a car HAS wheels",
    "Admin / User": "inheritance: an admin IS A user (with extra permissions)",
    "Playlist / Song": "composition: a playlist HAS songs",
}
print("\nExercise 6")
for pair, answer in answers.items():
    print(f"  {pair:<17} {answer}")

print("\nAll lecture 22 solutions check out.")
