# Lecture 22 - duck typing: what an object can DO matters, not what it IS.
# Run:  python lectures/22-oop-inheritance-and-polymorphism/examples/duck_typing.py


class CardPayment:
    def __init__(self, card_number):
        self.card_number = card_number

    def pay(self, amount):
        return f"charged R{amount:.2f} to card ending {self.card_number[-4:]}"


class MobileMoney:
    def __init__(self, phone):
        self.phone = phone

    def pay(self, amount):
        return f"sent R{amount:.2f} request to {self.phone}"


class Voucher:
    def __init__(self, value):
        self.value = value

    def pay(self, amount):
        if amount > self.value:
            raise ValueError(f"voucher worth R{self.value} cannot pay R{amount}")
        self.value -= amount
        return f"paid R{amount:.2f} with a voucher, R{self.value:.2f} left on it"


def checkout(payment, amount):
    """Works with ANY object that has a pay(amount) method. No common parent class needed."""
    return payment.pay(amount)


print("Three unrelated classes, one checkout function:")
for method in [CardPayment("4539148803436467"), MobileMoney("082 555 0101"), Voucher(500)]:
    print(f"  {type(method).__name__:<12} {checkout(method, 120)}")

print("\nAn object without pay() is not a payment method:")
try:
    checkout("cash", 120)
except AttributeError as error:
    print(f"  checkout('cash', 120) -> AttributeError: {error}")

print("\nPolymorphism built into Python's own types:")
for value in ["hello", [1, 2, 3], {"a": 1, "b": 2}, range(10)]:
    print(f"  len({value!r}) = {len(value)}")
print(f"  3 + 4 = {3 + 4},  'ab' + 'cd' = {'ab' + 'cd'!r},  [1] + [2] = {[1] + [2]}")

assert checkout(Voucher(500), 120) == "paid R120.00 with a voucher, R380.00 left on it"
