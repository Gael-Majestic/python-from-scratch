# Lecture 21 - encapsulation: a read-only balance, a validating setter, and name mangling.
# Run:  python lectures/21-oop-encapsulation-and-special-methods/examples/encapsulation.py


class BankAccount:
    """The balance can only change through deposit() and withdraw(), which check the rules."""

    def __init__(self, owner):
        self.owner = owner
        self._balance = 0  # internal: one underscore means "do not touch from outside"
        self._history = []

    @property
    def balance(self):  # account.balance runs this
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount
        self._history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount
        self._history.append(("withdraw", amount))

    def statement(self):
        lines = [f"{kind:<9}{amount:>8,.2f}" for kind, amount in self._history]
        return "\n".join(lines + [f"{'balance':<9}{self._balance:>8,.2f}"])


account = BankAccount("Thandi")
account.deposit(500)
account.withdraw(120)
print(f"account.balance = {account.balance}  (reads like an attribute, runs a method)")
try:
    account.balance = 1_000_000
except AttributeError as error:
    print(f"account.balance = 1_000_000 -> AttributeError: {error}")
try:
    account.withdraw(10_000)
except ValueError as error:
    print(f"account.withdraw(10_000) -> ValueError: {error}")
print("Statement:\n" + account.statement())


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius  # this line goes through the setter, so it is validated too

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):  # t.celsius = value runs this gatekeeper
        if value < -273.15:
            raise ValueError(f"{value} C is below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):  # computed on demand, always consistent with celsius
        return self._celsius * 9 / 5 + 32


print("\nA validating setter and a computed property:")
t = Temperature(25)
print(f"  t.celsius = {t.celsius}, t.fahrenheit = {t.fahrenheit}")
t.celsius = 100
print(f"  after t.celsius = 100: t.fahrenheit = {t.fahrenheit}")
for bad in (-300,):
    try:
        t.celsius = bad
    except ValueError as error:
        print(f"  t.celsius = {bad} -> ValueError: {error}; still {t.celsius}")
try:
    Temperature(-500)
except ValueError as error:
    print(f"  Temperature(-500) -> ValueError: {error}  (the rule holds from the start)")


class Secretive:
    def __init__(self):
        self.__code = 1234  # two underscores: Python renames it


s = Secretive()
print("\nName mangling: self.__code is stored as", [name for name in vars(s)])
print("(it is a guard against accidental name clashes, not a lock; one underscore is the usual convention)")

assert account.balance == 380 and t.celsius == 100 and t.fahrenheit == 212
assert "_Secretive__code" in vars(s)
