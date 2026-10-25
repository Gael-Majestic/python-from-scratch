# Lecture 6 - turning a decision table into code, then checking every row.
#
#   age        student   weekend   price
#   under 12   -         -         R50
#   12+        yes       no        R60
#   12+        yes       yes       R80
#   12+        no        no        R90
#   12+        no        yes       R110
#
# Run:  python lectures/06-making-decisions/examples/ticket_prices.py

cases = [
    # (age, student, weekend, expected price)
    (8, False, False, 50),
    (8, True, True, 50),
    (20, True, False, 60),
    (20, True, True, 80),
    (35, False, False, 90),
    (35, False, True, 110),
    (12, False, False, 90),  # the boundary: 12 is NOT "under 12"
]

print(f"{'age':>4} {'student':<8}{'weekend':<8}{'price':>6}")
for age, student, weekend, expected in cases:
    # Nested version: each level of the table is one level of if.
    if age < 12:
        price = 50
    else:
        if student:
            if weekend:
                price = 80
            else:
                price = 60
        else:
            if weekend:
                price = 110
            else:
                price = 90

    # The same rules with a flat chain of combined conditions.
    if age < 12:
        flat_price = 50
    elif student and weekend:
        flat_price = 80
    elif student:
        flat_price = 60
    elif weekend:
        flat_price = 110
    else:
        flat_price = 90

    print(f"{age:>4} {student!s:<8}{weekend!s:<8}{'R' + str(price):>6}")
    assert price == flat_price == expected, (age, student, weekend)

print("\nBoth versions give the price in the table for every row.")
