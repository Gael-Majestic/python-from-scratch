# Lecture 3 - and, or, not: truth tables, short-circuiting, truthiness and a classic trap.
# Run:  python lectures/03-operators-and-expressions/examples/logic.py

print("Truth table:")
print(f"  {'a':<7}{'b':<7}{'a and b':<10}{'a or b':<9}not a")
for a in (True, False):
    for b in (True, False):
        print(f"  {a!s:<7}{b!s:<7}{a and b!s:<10}{a or b!s:<9}{not a}")

print("\nMay the student write the exam? (attendance at least 80% AND fees paid)")
for attendance, paid in [(0.85, True), (0.85, False), (0.70, True)]:
    may_write = attendance >= 0.8 and paid
    print(f"  attendance {attendance:.0%}, paid {paid!s:<5} -> {may_write}")

print("\nShort-circuiting: the right side is only evaluated when needed")
count, total = 0, 500
safe = count != 0 and total / count > 50  # the division never happens when count is 0
print(f"  count = 0: count != 0 and total / count > 50  ->  {safe}  (no ZeroDivisionError)")

print("\nTruthiness: empty and zero values count as False")
for value in [0, 7, 0.0, "", "hi", None, [], [1]]:
    print(f"  {value!r:<6} counts as {bool(value)}")

print('\nThe trap: answer == "yes" or "y"')
answer = "no"
wrong = answer == "yes" or "y"  # read by Python as (answer == "yes") or ("y")
right = answer == "yes" or answer == "y"
also_right = answer in ("yes", "y")
print(f"  answer = {answer!r}")
print(f'  answer == "yes" or "y"              -> {wrong!r}   (a non-empty string: counts as True!)')
print(f'  answer == "yes" or answer == "y"    -> {right}')
print(f'  answer in ("yes", "y")              -> {also_right}')

assert bool(wrong) is True and right is False and also_right is False
for a in (True, False):  # De Morgan: not (a and b) is the same as (not a) or (not b)
    for b in (True, False):
        assert (not (a and b)) == ((not a) or (not b))
