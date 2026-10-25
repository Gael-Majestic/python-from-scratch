# Lecture 2 - solutions to the exercises.
# Run:  python lectures/02-values-types-and-variables/solutions.py

# Exercise 1 - predict the type
predictions = {
    "7": int,
    "7.0": float,
    '"7"': str,
    "True": bool,
    "None": type(None),
    "3 / 1": float,  # / always gives a float, even when the result is whole
    "3 // 1": int,  # // (floor division) of two ints gives an int
}
print("Exercise 1")
for expression, expected in predictions.items():
    actual = type(eval(expression))
    print(f"  {expression:<7} -> {actual.__name__}")
    assert actual is expected

# Exercise 2 - trace table
#   line           x    y
#   x = 2          2
#   y = x * 3      2    6
#   x = y - x      4    6
#   y = y + x      4    10
#   x = x * x      16   10
x = 2
y = x * 3
x = y - x
y = y + x
x = x * x
print(f"\nExercise 2: x = {x}, y = {y}")
assert (x, y) == (16, 10)

# Exercise 3 - swap, two ways
left = "salt"
right = "pepper"
temporary = left  # keep the old left before we overwrite it
left = right
right = temporary
print(f"\nExercise 3a (temporary variable): left = {left}, right = {right}")
assert (left, right) == ("pepper", "salt")

left, right = right, left  # Python's tuple swap (swaps them back)
print(f"Exercise 3b (tuple swap):         left = {left}, right = {right}")
assert (left, right) == ("salt", "pepper")

# Exercise 4 - seconds in a non-leap year
SECONDS_PER_MINUTE = 60
MINUTES_PER_HOUR = 60
HOURS_PER_DAY = 24
DAYS_PER_YEAR = 365
seconds_per_year = SECONDS_PER_MINUTE * MINUTES_PER_HOUR * HOURS_PER_DAY * DAYS_PER_YEAR
print(f"\nExercise 4: {seconds_per_year:,} seconds in a year")
assert seconds_per_year == 31_536_000

# Exercise 5 - names
names = {
    "2nd_place": "invalid: starts with a digit (use second_place)",
    "my-score": "invalid: '-' means minus (use my_score)",
    "class": "invalid: a Python keyword (use class_name or school_class)",
    "Total": "valid but bad style: variables are lowercase (total)",
    "x": "valid but meaningless: say what it holds",
    "average_mark": "valid and good",
    "print": "valid but dangerous: hides the built-in print function",
}
print("\nExercise 5")
for name, verdict in names.items():
    print(f"  {name:<13} {verdict}")
assert not "2nd_place".isidentifier() and not "my-score".isidentifier()
assert "average_mark".isidentifier()

print("\nAll lecture 2 solutions check out.")
