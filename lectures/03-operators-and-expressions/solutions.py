# Lecture 3 - solutions to the exercises.
# Run:  python lectures/03-operators-and-expressions/solutions.py

# Exercise 1 - evaluate by hand
#   10 - 2 * 3          -> 10 - 6 = 4
#   (10 - 2) * 3        -> 8 * 3 = 24
#   2 ** 3 ** 2         -> 2 ** 9 = 512   (** works right to left)
#   17 % 4 + 17 // 4    -> 1 + 4 = 5
#   not 3 > 2 or 1 > 2  -> (not True) or False = False or False = False
answers = {
    "10 - 2 * 3": 4,
    "(10 - 2) * 3": 24,
    "2 ** 3 ** 2": 512,
    "17 % 4 + 17 // 4": 5,
    "not 3 > 2 or 1 > 2": False,
}
print("Exercise 1")
for expression, expected in answers.items():
    print(f"  {expression:<20} = {eval(expression)}")
    assert eval(expression) == expected

# Exercise 2 - 7384 seconds in hours, minutes and seconds
duration = 7384
hours = duration // 3600
minutes = duration % 3600 // 60  # first the seconds left after whole hours, then whole minutes
seconds = duration % 60
print(f"\nExercise 2: {duration} s = {hours} h {minutes} min {seconds} s")
assert (hours, minutes, seconds) == (2, 3, 4)
assert hours * 3600 + minutes * 60 + seconds == duration

# Exercise 3 - leap years
print("\nExercise 3")
for year in [2024, 1900, 2000, 2026]:
    is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    print(f"  {year}: {'leap year' if is_leap else 'not a leap year'}")
assert [(y % 4 == 0 and y % 100 != 0) or y % 400 == 0 for y in [2024, 1900, 2000, 2026]] == [
    True,
    False,
    True,
    False,
]

# Exercise 4 - digits of a three-digit number
n = 507
last = n % 10
first = n // 100
middle = n // 10 % 10
print(f"\nExercise 4: {n}: first digit {first}, last digit {last}, sum of digits {first + middle + last}")
assert (first, middle, last) == (5, 0, 7) and first + middle + last == 12

# Exercise 5 - the trap
# Python reads  answer == "yes" or "y"  as  (answer == "yes") or "y".
# When the comparison is False, "or" returns its right side, the string "y", which is not empty and
# therefore counts as True.
answer = "no"
print(f'\nExercise 5: for answer = "no", the wrong version gives {(answer == "yes" or "y")!r}')
assert answer == "yes" or "y"  # always "true": the bug
assert not (answer == "yes" or answer == "y")  # correct version 1
assert answer not in ("yes", "y")  # correct version 2

print("\nAll lecture 3 solutions check out.")
