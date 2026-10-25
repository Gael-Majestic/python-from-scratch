# Lecture 8 - what range() produces.
# Run:  python lectures/08-for-loops-and-range/examples/range_explained.py

calls = ["range(5)", "range(2, 6)", "range(0, 10, 3)", "range(5, 0, -1)", "range(1, 11)", "range(3, 3)"]
for call in calls:
    numbers = list(eval(call))  # list() asks range for all its numbers at once
    print(f"{call:<17} -> {numbers}")

print("\nrange(stop) never includes stop, just like slicing:")
print(f"  len(range(5)) = {len(range(5))}, and 5 in range(5) is {5 in range(5)}")

print("\nCounting with a for loop: no counter to create, test or update")
for i in range(1, 6):
    print(f"  {i} x 7 = {i * 7}")

print("\nThe same with while needs all three parts by hand:")
i = 1  # initialise
while i < 6:  # test
    print(f"  {i} x 7 = {i * 7}")
    i += 1  # change

print("\nA for loop over a string visits each character:")
for letter in "CAT":
    print(f"  letter = {letter!r}")

print(f"\nrange(1_000_000_000) is cheap until used: {range(1_000_000_000)!r}")

assert list(range(0, 10, 3)) == [0, 3, 6, 9] and list(range(5, 0, -1)) == [5, 4, 3, 2, 1]
assert list(range(3, 3)) == []
