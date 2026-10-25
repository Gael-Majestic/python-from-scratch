# Lecture 16 - generator expressions save memory; any and all answer yes/no questions.
# Run:  python lectures/16-comprehensions-and-functional-tools/examples/generators_any_all.py

import sys

as_list = [n * n for n in range(1_000_000)]  # builds and keeps a million numbers
as_generator = (n * n for n in range(1_000_000))  # builds nothing yet
print(f"list of 1,000,000 squares: {sys.getsizeof(as_list):>12,} bytes (the list alone)")
print(f"generator of the same:     {sys.getsizeof(as_generator):>12,} bytes")
print(f"sums are equal: {sum(as_list) == sum(as_generator)}")

print("\nA generator can be used only once:")
squares = (n * n for n in range(4))
print(f"  first sum:  {sum(squares)}")
print(f"  second sum: {sum(squares)}   (it is already empty)")

marks = [67, 45, 82, 91, 38]
print(f"\nmarks: {marks}")
print(f"  any(m < 50 for m in marks)         -> {any(m < 50 for m in marks)}   (did anyone fail?)")
print(f"  all(0 <= m <= 100 for m in marks)  -> {all(0 <= m <= 100 for m in marks)}   (all valid?)")
print(f"  all(m >= 50 for m in marks)        -> {all(m >= 50 for m in marks)}  (did everyone pass?)")

checked = []


def is_negative(x):
    checked.append(x)
    return x < 0


print("\nany() stops at the first True:")
any(is_negative(x) for x in [5, -2, 8, 9, 10])
print(f"  values checked: {checked}  (8, 9 and 10 were never needed)")

print("\nmap and filter, and the comprehensions that say the same:")
doubled = list(map(lambda x: x * 2, [1, 2, 3]))
evens = list(filter(lambda x: x % 2 == 0, range(10)))
print(f"  map(lambda x: x * 2, [1, 2, 3])       -> {doubled}   = [x * 2 for x in [1, 2, 3]]")
print(f"  filter(lambda x: x % 2 == 0, range(10)) -> {evens} = [x for x in range(10) if x % 2 == 0]")

assert sys.getsizeof(as_generator) < 1000 < sys.getsizeof(as_list)
assert checked == [5, -2] and doubled == [2, 4, 6] and evens == [0, 2, 4, 6, 8]
