# Lecture 2 - a tour of the basic types.
# Run:  python lectures/02-values-types-and-variables/examples/types_tour.py

import math

values = [42, -7, 3.14, 1e6, "Hello", "", True, False, None]
for value in values:
    print(f"{value!r:<10} has type {type(value).__name__}")

print("\nSame-looking values, different types:")
print(f"  42 + 8     = {42 + 8!r}")
print(f"  '42' + '8' = {'42' + '8'!r}   (text is joined, not added)")
print(f"  '42' * 3   = {'42' * 3!r}")

print("\nIntegers are exact and can be huge:")
big = 2**100
print(f"  2**100 = {big}")

print("\nFloats are approximate:")
total = 0.1 + 0.2
print(f"  0.1 + 0.2        = {total}")
print(f"  0.1 + 0.2 == 0.3 -> {total == 0.3}")
print(f"  round(total, 2) == 0.3 -> {round(total, 2) == 0.3}")
print(f"  math.isclose(total, 0.3) -> {math.isclose(total, 0.3)}")

print("\nConverting between types (more in lecture 5):")
print(f"  int('42') + 8 = {int('42') + 8}")
print(f"  str(42) + '8' = {str(42) + '8'!r}")

assert type(42) is int and type(3.14) is float and type("42") is str and type(None).__name__ == "NoneType"
assert big == 1267650600228229401496703205376
assert total != 0.3 and math.isclose(total, 0.3)
