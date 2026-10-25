# Lecture 20 - what self really is.
# Run:  python lectures/20-oop-classes-and-objects/examples/self_explained.py


class BankAccount:
    def __init__(self, owner, balance=0):
        print(f"  __init__ running: self is a new, empty object at id {id(self)}")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        print(f"  deposit running: self is the object at id {id(self)} (owner {self.owner!r})")
        self.balance += amount


print("Creating thandi = BankAccount('Thandi'):")
thandi = BankAccount("Thandi")
print(f"  the name thandi now refers to the object at id {id(thandi)}  <- the same object")

print("\nthandi.deposit(500):")
thandi.deposit(500)
print("\nBankAccount.deposit(thandi, 200)  <- exactly what Python does behind the scenes:")
BankAccount.deposit(thandi, 200)
print(f"thandi.balance = {thandi.balance}")

print("\nThe same method, a different object, so a different self:")
ben = BankAccount("Ben", 250)
ben.deposit(100)
print(f"thandi.balance = {thandi.balance}, ben.balance = {ben.balance}")

print("\nEach object stores its own data (vars() shows it):")
print(f"  vars(thandi) = {vars(thandi)}")
print(f"  vars(ben)    = {vars(ben)}")
print("The methods are stored once, in the class, and shared:")
print(f"  'deposit' in vars(thandi): {'deposit' in vars(thandi)}")
print(f"  'deposit' in vars(BankAccount): {'deposit' in vars(BankAccount)}")

print("\nForgetting self in a method definition:")


class Broken:
    def greet():  # noqa: N805 - the mistake we want to show
        return "hi"


try:
    Broken().greet()
except TypeError as error:
    print(f"  Broken().greet() -> TypeError: {error}")
    print("  (Python passed the object as an argument, but greet() has no parameter for it)")

assert thandi.balance == 700 and ben.balance == 350
assert vars(thandi) == {"owner": "Thandi", "balance": 700}
