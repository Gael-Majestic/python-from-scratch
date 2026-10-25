# Lecture 21 - class attributes, the shared-list trap, @classmethod and dataclasses.
# Run:  python lectures/21-oop-encapsulation-and-special-methods/examples/class_attributes_and_dataclasses.py

from dataclasses import FrozenInstanceError, dataclass


class SavingsAccount:
    interest_rate = 0.05  # class attribute: one value shared by every account
    count = 0  # class attribute: how many accounts have been created

    def __init__(self, owner, balance):
        self.owner = owner  # instance attributes: one per account
        self.balance = balance
        SavingsAccount.count += 1

    def add_interest(self):
        self.balance += self.balance * self.interest_rate  # found on the class

    @classmethod
    def from_string(cls, text):  # an alternative constructor: SavingsAccount.from_string("Ben:1000")
        owner, balance = text.split(":")
        return cls(owner, float(balance))


a = SavingsAccount("Thandi", 1000)
b = SavingsAccount.from_string("Ben:2000")
print(f"accounts created: {SavingsAccount.count}")
print(f"a.interest_rate = {a.interest_rate}, b.interest_rate = {b.interest_rate}  (both read the class)")
SavingsAccount.interest_rate = 0.07  # change it once, on the class
print(f"after SavingsAccount.interest_rate = 0.07: a sees {a.interest_rate}, b sees {b.interest_rate}")
a.add_interest()
print(f"a.balance after interest: {a.balance:.2f}")
print(f"vars(a) = {vars(a)}  (interest_rate is not stored in the object)")


class TeamBroken:
    members = []  # one list, shared by every team!

    def __init__(self, name):
        self.name = name


class Team:
    def __init__(self, name):
        self.name = name
        self.members = []  # a new list for each team


print("\nThe shared-list trap:")
x, y = TeamBroken("X"), TeamBroken("Y")
x.members.append("Amara")
print(f"  TeamBroken: added Amara to X; Y's members are {y.members}  <- wrong!")
x, y = Team("X"), Team("Y")
x.members.append("Amara")
print(f"  Team:       added Amara to X; Y's members are {y.members}")


@dataclass(order=True)
class Product:
    price: float  # fields are compared in this order when sorting
    name: str
    quantity: int = 0


print("\nA dataclass writes __init__, __repr__, __eq__ (and comparisons with order=True):")
kettle = Product(499.0, "Kettle", 3)
print(f"  {kettle!r}")
print(f"  equal to an identical product: {kettle == Product(499.0, 'Kettle', 3)}")
print(f"  sorted by price: {sorted([kettle, Product(249.0, 'Mouse'), Product(649.0, 'Toaster')])}")


@dataclass(frozen=True)
class Point:
    x: float
    y: float


p = Point(1, 2)
try:
    p.x = 10
except FrozenInstanceError:
    print(f"  {p!r} is frozen: p.x = 10 -> FrozenInstanceError")

assert SavingsAccount.count == 2 and round(a.balance, 2) == 1070.0 and b.owner == "Ben"
assert x.members == ["Amara"] and y.members == [] and kettle == Product(499.0, "Kettle", 3)
