# Lecture 2 - a variable is a name tied to a value.
#
# id(value) gives a number that identifies one particular object in memory. Two names with the same
# id() are tied to the same object. We use it here only to SEE the labels; you rarely need it.
#
# Run:  python lectures/02-values-types-and-variables/examples/variables_are_labels.py

a = 1000
b = a  # b is tied to the same object as a
print("after a = 1000 and b = a:")
print(f"  a = {a}, b = {b}, same object: {id(a) == id(b)}")

a = 2000  # a is re-tied to a NEW object; b stays where it was
print("after a = 2000:")
print(f"  a = {a}, b = {b}, same object: {id(a) == id(b)}")
assert b == 1000, "moving the label a does not move b"

# The right-hand side is worked out first, using the current value, then the name is re-tied.
count = 5
print("\ncount = 5, then count = count + 1:")
print(f"  step 1: the right side is count + 1 = {count} + 1 = {count + 1}")
count = count + 1
print(f"  step 2: the name count is tied to {count}")

count += 10  # shortcut for count = count + 10
print(f"  after count += 10, count is {count}")
assert count == 16
