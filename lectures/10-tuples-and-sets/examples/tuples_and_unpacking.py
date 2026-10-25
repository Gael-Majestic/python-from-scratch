# Lecture 10 - tuples as records, immutability and unpacking.
# Run:  python lectures/10-tuples-and-sets/examples/tuples_and_unpacking.py

student = ("Thandi", 21, "Computer Science")  # one thing made of several parts
print(f"student = {student}")
print(f"  student[0] = {student[0]!r}, len = {len(student)}, 21 in student: {21 in student}")

try:
    student[1] = 22
except TypeError as error:
    print(f"  student[1] = 22 -> TypeError: {error}")

print("\nUnpacking: one name per item")
name, age, course = student
print(f"  name = {name!r}, age = {age}, course = {course!r}")

print("\nThe comma makes the tuple, not the brackets:")
print(f"  type((5)) = {type((5)).__name__}, type((5,)) = {type((5,)).__name__}")
packed = 3, 4  # packing without brackets
print(f"  packed = 3, 4 gives {packed!r}")

print("\nStar unpacking collects the rest:")
first, *rest = [10, 20, 30, 40]
*others, last = [10, 20, 30, 40]
print(f"  first = {first}, rest = {rest}")
print(f"  others = {others}, last = {last}")

print("\nSwapping is packing then unpacking:")
a, b = 1, 2
a, b = b, a  # right side first: (2, 1), then unpacked into a and b
print(f"  a = {a}, b = {b}")

print("\nFunctions can return several values as a tuple:")
quotient, remainder = divmod(17, 5)
print(f"  divmod(17, 5) = {divmod(17, 5)} -> quotient {quotient}, remainder {remainder}")

print("\nUnpacking in a loop over records:")
records = [("Amara", 82), ("Ben", 67), ("Chen", 91)]
for record_name, mark in records:
    print(f"  {record_name:<6} {mark}")

print("\nToo many values to unpack:")
try:
    x, y = (1, 2, 3)
except ValueError as error:
    print(f"  x, y = (1, 2, 3) -> ValueError: {error}")

assert (name, age) == ("Thandi", 21) and rest == [20, 30, 40] and (a, b) == (2, 1)
assert (quotient, remainder) == (3, 2) and type((5,)) is tuple and type((5)) is int
