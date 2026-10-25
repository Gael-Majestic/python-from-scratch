# Lecture 16 - every comprehension is a folded loop.
# Run:  python lectures/16-comprehensions-and-functional-tools/examples/comprehension_vs_loop.py

marks = [67, 45, 82, 91, 38]
names = ["Amara", "Ben", "Chen", "Dineo", "Erik"]

# 1. Transform every item
loop_result = []
for n in range(1, 6):
    loop_result.append(n * n)
comprehension = [n * n for n in range(1, 6)]
print(f"squares:         loop {loop_result} == comprehension {comprehension}")
assert loop_result == comprehension

# 2. Filter
loop_result = []
for m in marks:
    if m >= 50:
        loop_result.append(m)
comprehension = [m for m in marks if m >= 50]
print(f"passed marks:    {comprehension}")
assert loop_result == comprehension

# 3. Transform and filter
loop_result = []
for name in names:
    if len(name) > 3:
        loop_result.append(name.upper())
comprehension = [name.upper() for name in names if len(name) > 3]
print(f"long names:      {comprehension}")
assert loop_result == comprehension

# 4. Choose a value for each item (conditional expression BEFORE the for)
comprehension = ["pass" if m >= 50 else "fail" for m in marks]
print(f"results:         {comprehension}")

# 5. Dict comprehension
loop_dict = {}
for name, mark in zip(names, marks):
    loop_dict[name] = mark
dict_comprehension = {name: mark for name, mark in zip(names, marks)}
print(f"mark by name:    {dict_comprehension}")
assert loop_dict == dict_comprehension

# 6. Set comprehension
initials = {name[0] for name in ["Amara", "Ben", "Anele", "Bongi"]}
print(f"initials:        {sorted(initials)}")

# 7. Two for clauses, in the same order as nested loops
loop_result = []
for row in range(1, 3):
    for col in range(1, 4):
        loop_result.append((row, col))
comprehension = [(row, col) for row in range(1, 3) for col in range(1, 4)]
print(f"grid cells:      {comprehension}")
assert loop_result == comprehension

print("\nA comprehension used only for printing builds a useless list of None:")
useless = [print(f"  {n}") for n in range(2)]
print(f"  useless = {useless}   -> use a normal loop for side effects")

assert comprehension[-1] == (2, 3) and useless == [None, None]
