# Lecture 16 - solutions to the exercises.
# Run:  python lectures/16-comprehensions-and-functional-tools/solutions.py

# Exercise 1 - squares of the even numbers 1..20
squares = [n * n for n in range(1, 21) if n % 2 == 0]
print(f"Exercise 1: {squares}")
assert squares == [4, 16, 36, 64, 100, 144, 196, 256, 324, 400]

# Exercise 2 - word lengths
sentence = "comprehensions make python code shorter"
lengths = {word: len(word) for word in sentence.split()}
print(f"Exercise 2: {lengths}")
assert lengths["python"] == 6 and len(lengths) == 5

# Exercise 3 - distinct first letters, uppercase
names = ["amara", "Ben", "anele", "bongi", "Chen"]
first_letters = {name[0].upper() for name in names}
print(f"Exercise 3: {sorted(first_letters)}")
assert first_letters == {"A", "B", "C"}

# Exercise 4 - sort by category A-Z, then price high-low
products = [
    ("Mouse", "office", 249),
    ("Kettle", "kitchen", 499),
    ("Lamp", "office", 399),
    ("Toaster", "kitchen", 649),
]
ordered = sorted(products, key=lambda p: (p[1], -p[2]))
print(f"Exercise 4: {[p[0] for p in ordered]}")
assert [p[0] for p in ordered] == ["Toaster", "Kettle", "Lamp", "Mouse"]

# Exercise 5 - flatten a matrix (two for clauses, in loop order: outer first)
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [value for row in matrix for value in row]
print(f"Exercise 5: {flat}")
assert flat == [1, 2, 3, 4, 5, 6]

# Exercise 6 - all and any
marks = [55, 78, 92, 40, 66]
all_valid = all(0 <= m <= 100 for m in marks)
any_distinction = any(m >= 75 for m in marks)
print(f"Exercise 6: all valid {all_valid}, any distinction {any_distinction}")
assert all_valid and any_distinction

# Exercise 7 - map/filter rewritten
functional = list(map(lambda x: x * 2, filter(lambda x: x % 3 == 0, range(20))))
comprehension = [x * 2 for x in range(20) if x % 3 == 0]
print(f"Exercise 7: {comprehension}")
assert functional == comprehension == [0, 6, 12, 18, 24, 30, 36]

print("\nAll lecture 16 solutions check out.")
