# Lecture 17 - raising exceptions, a custom exception type, and a traceback through three functions.
# Run:  python lectures/17-errors-and-exceptions/examples/raising_errors.py

import traceback


class InsufficientFundsError(Exception):
    """Raised when a withdrawal is larger than the balance."""


def withdraw(balance, amount):
    """Return the new balance. Raises ValueError or InsufficientFundsError for impossible requests."""
    if amount <= 0:
        raise ValueError(f"amount must be positive, got {amount}")
    if amount > balance:
        raise InsufficientFundsError(f"balance R{balance}, requested R{amount}")
    return balance - amount


print("The caller decides how to report each problem:")
balance = 500
for amount in [200, -50, 1000, 300]:
    try:
        balance = withdraw(balance, amount)
    except InsufficientFundsError as error:
        print(f"  withdraw R{amount}: declined ({error})")
    except ValueError as error:
        print(f"  withdraw R{amount}: invalid request ({error})")
    else:
        print(f"  withdraw R{amount}: OK, balance now R{balance}")


def monthly_fee(balance):
    return withdraw(balance, 50)


def end_of_month(balance):
    return monthly_fee(balance)


print("\nAn uncaught exception travels up through every caller. The traceback shows the path:")
try:
    end_of_month(20)
except InsufficientFundsError:
    text = traceback.format_exc()  # the traceback Python would have printed
    for line in text.strip().splitlines():
        print("  | " + line)

assert balance == 0 and "end_of_month" in text and "monthly_fee" in text
