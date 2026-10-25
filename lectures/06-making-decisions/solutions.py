# Lecture 6 - solutions to the exercises.
# Run:  python lectures/06-making-decisions/solutions.py

# Exercise 1 - even or odd
print("Exercise 1")
for number in [10, 7]:
    if number % 2 == 0:
        kind = "even"
    else:
        kind = "odd"
    print(f"  {number} is {kind}")
    assert kind == ("even" if number == 10 else "odd")

# Exercise 2 - largest of three, without max()
print("\nExercise 2")
for a, b, c in [(3, 9, 4), (7, 2, 7), (-1, -5, -3)]:
    if a >= b and a >= c:
        largest = a
    elif b >= c:  # here we know a is not the largest, so it is b or c
        largest = b
    else:
        largest = c
    print(f"  largest of {a}, {b}, {c} is {largest}")
    assert largest == max(a, b, c)

# Exercise 3 - leap year with if/elif/else
print("\nExercise 3")
for year in [2024, 1900, 2000, 2026]:
    if year % 400 == 0:
        leap = True
    elif year % 100 == 0:
        leap = False
    elif year % 4 == 0:
        leap = True
    else:
        leap = False
    print(f"  {year}: {leap}")
    assert leap == (year in (2024, 2000))

# Exercise 4 - triangles
print("\nExercise 4")
for a, b, c in [(3, 3, 3), (3, 3, 5), (3, 4, 5), (1, 2, 10)]:
    if a + b <= c or a + c <= b or b + c <= a:
        kind = "not a triangle"  # check the impossible case first
    elif a == b == c:
        kind = "equilateral"
    elif a == b or b == c or a == c:
        kind = "isosceles"
    else:
        kind = "scalene"
    print(f"  sides {a}, {b}, {c}: {kind}")
assert kind == "not a triangle"

# Exercise 5 - tiered electricity bill
print("\nExercise 5")
bills = {}
for kwh in [30, 120, 200]:
    if kwh <= 50:
        bill = kwh * 1.50
    elif kwh <= 150:
        bill = 50 * 1.50 + (kwh - 50) * 2.00
    else:
        bill = 50 * 1.50 + 100 * 2.00 + (kwh - 150) * 2.75
    bills[kwh] = bill
    print(f"  {kwh:>3} kWh: R{bill:,.2f}")
assert bills == {30: 45.0, 120: 215.0, 200: 412.5}

# Exercise 6 - flatten a nested if
logged_in, is_admin = True, True
print("\nExercise 6")
if logged_in and is_admin:
    print("  Admin panel")

print("\nAll lecture 6 solutions check out.")
