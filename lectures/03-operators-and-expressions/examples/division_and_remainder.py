# Lecture 3 - what // and % are good for.
# Run:  python lectures/03-operators-and-expressions/examples/division_and_remainder.py

sweets, children = 17, 5
each = sweets // children
left_over = sweets % children
print(f"{sweets} sweets for {children} children: {each} each, {left_over} left over")
print(f"  check: {each} * {children} + {left_over} = {each * children + left_over}")

print("\nEven or odd (n % 2 is 0 for even numbers):")
for n in [4, 7, 10, 13]:
    print(f"  {n:>2} % 2 = {n % 2}  ->  {'even' if n % 2 == 0 else 'odd'}")

print("\nTaking a number apart with // 10 and % 10:")
n = 4732
print(f"  last digit of {n}:         {n} % 10  = {n % 10}")
print(f"  without the last digit:    {n} // 10 = {n // 10}")

print("\nConverting minutes:")
minutes = 135
print(f"  {minutes} minutes = {minutes // 60} h {minutes % 60} min")

print("\nClock arithmetic (wrap around at 24):")
for start, extra in [(22, 5), (9, 3), (23, 25)]:
    print(f"  {extra:>2} hours after {start:02d}:00 it is {(start + extra) % 24:02d}:00")

print("\nFloor division rounds DOWN, also for negative numbers:")
print(f"  7 // 2 = {7 // 2},  -7 // 2 = {-7 // 2},  7 / 2 = {7 / 2}")

assert (17 // 5, 17 % 5) == (3, 2)
assert (4732 % 10, 4732 // 10) == (2, 473)
assert (135 // 60, 135 % 60) == (2, 15)
assert (22 + 5) % 24 == 3
assert -7 // 2 == -4
