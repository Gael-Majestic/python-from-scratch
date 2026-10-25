# Lecture 20 - why objects? The same bank account, as a dict with functions and as a class.
# Run:  python lectures/20-oop-classes-and-objects/examples/why_objects.py

print("=== Version 1: a dictionary and separate functions ===")


def deposit(account, amount):
    if amount <= 0:
        raise ValueError("deposit must be positive")
    account["balance"] += amount


account = {"owner": "Thandi", "balance": 0}
deposit(account, 500)
print(f"after deposit(account, 500): {account}")

account["balance"] = -1_000_000  # nothing stops this: the rule in deposit() is simply skipped
print(f"any line can break the rules: {account}")

account["balanse"] = 50  # a typo silently creates a NEW key
print(f"a typo creates a new key:     {account}")

student = {"name": "Ben", "balance": 30}  # a different kind of thing that happens to have a 'balance'
deposit(student, 10)  # nothing complains
print(f"deposit() even works on a student dict: {student}")


print("\n=== Version 2: a class ===")


class BankAccount:
    """A bank account with an owner and a balance."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def describe(self):
        return f"{self.owner}: R{self.balance:,.2f}"


thandi = BankAccount("Thandi")
thandi.deposit(500)
print(f"thandi.describe() -> {thandi.describe()}")
print(f"thandi is a {type(thandi).__name__}; the data and its operations travel together")

try:
    thandi.deposit(-50)
except ValueError as error:
    print(f"the rule lives with the data: thandi.deposit(-50) -> ValueError: {error}")

ben = BankAccount("Ben", 250)
print(f"a second object, with its own data: {ben.describe()}")
print(f"thandi still: {thandi.describe()}")
print("(lecture 21 shows how to also protect balance from direct changes)")

assert account["balance"] == -1_000_000 and "balanse" in account and student["balance"] == 40
assert thandi.balance == 500 and ben.balance == 250
