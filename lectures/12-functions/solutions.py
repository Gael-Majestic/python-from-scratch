# Lecture 12 - solutions to the exercises.
# Run:  python lectures/12-functions/solutions.py


# Exercise 1 - is_even
def is_even(n):
    """Return True if n is even."""
    return n % 2 == 0  # the comparison already IS True or False: no if needed


evens = [n for n in range(1, 11) if is_even(n)]
print(f"Exercise 1: even numbers 1-10: {evens}")
assert evens == [2, 4, 6, 8, 10]


# Exercise 2 - temperature table
def celsius_to_fahrenheit(celsius):
    """Convert degrees Celsius to degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


print("Exercise 2")
for c in range(0, 41, 10):
    print(f"  {c:>3} C = {celsius_to_fahrenheit(c):5.1f} F")
assert celsius_to_fahrenheit(100) == 212 and celsius_to_fahrenheit(-40) == -40


# Exercise 3 - count vowels
def count_vowels(text):
    """Return the number of vowels (a, e, i, o, u) in text, ignoring case."""
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count


print(f"Exercise 3: {count_vowels('Programming in Python')} vowels")
assert count_vowels("Programming in Python") == 5 and count_vowels("rhythm") == 0


# Exercise 4 - build on a smaller function
def max_of_two(a, b):
    return a if a >= b else b


def max_of_three(a, b, c):
    return max_of_two(max_of_two(a, b), c)


print(f"Exercise 4: max_of_three(4, 9, 2) = {max_of_three(4, 9, 2)}")
assert max_of_three(4, 9, 2) == 9 and max_of_three(9, 4, 2) == 9 and max_of_three(2, 4, 9) == 9


# Exercise 5 - password problems
def password_problems(password):
    """Return a list of the problems with a password; an empty list means it is acceptable."""
    problems = []
    if len(password) < 8:
        problems.append("shorter than 8 characters")
    if not any(ch.isdigit() for ch in password):
        problems.append("no digit")
    if not any(ch.isupper() for ch in password):
        problems.append("no uppercase letter")
    return problems


print("Exercise 5")
for pw in ["abc", "longpassword", "Longpassword1"]:
    problems = password_problems(pw)
    print(f"  {pw!r:<16} {'OK' if not problems else ', '.join(problems)}")
assert password_problems("Longpassword1") == [] and len(password_problems("abc")) == 3


# Exercise 6 - refactor copied code into a function
# Before:
#   laptop_total = 12999 + 12999 * 0.15
#   mouse_total = 249 + 249 * 0.15
#   desk_total = 2500 + 2500 * 0.15
def with_vat(price, rate=0.15):
    """Return the price including VAT at the given rate (15% unless told otherwise)."""
    return price * (1 + rate)


totals = {
    item: round(with_vat(price), 2) for item, price in [("laptop", 12999), ("mouse", 249), ("desk", 2500)]
}
print(f"Exercise 6: {totals}")
assert totals == {"laptop": 14948.85, "mouse": 286.35, "desk": 2875.0}

print("\nAll lecture 12 solutions check out.")
