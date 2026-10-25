# Lecture 8 - everyday for-loop patterns on a class list.
# Run:  python lectures/08-for-loops-and-range/examples/loop_patterns.py

names = ["Amara", "Ben", "Chen", "Dineo", "Erik"]
marks = [67, 82, 45, 91, 58]

# Total and count: create the result variables BEFORE the loop, update them INSIDE.
total = 0
passed = 0
for mark in marks:
    total += mark
    if mark >= 50:
        passed += 1
average = total / len(marks)
print(f"Total {total}, average {average:.1f}, {passed} of {len(marks)} passed")

# Best so far
best = marks[0]
best_name = names[0]
for name, mark in zip(names, marks):
    if mark > best:
        best, best_name = mark, name
print(f"Highest mark: {best} ({best_name})")

# Search, stopping early, with for ... else
for name, mark in zip(names, marks):
    if mark < 50:
        print(f"First student below 50: {name} ({mark})")
        break
else:  # only runs when the loop ended WITHOUT break
    print("Everyone passed")

for mark in [70, 80, 90]:
    if mark < 50:
        break
else:
    print("In a class with marks 70, 80, 90 the else block runs: everyone passed")

# enumerate: positions without a manual counter
print("\nClass list:")
for position, name in enumerate(names, start=1):
    print(f"  {position}. {name}")

# zip: two lists side by side
print("\nReport:")
for name, mark in zip(names, marks):
    result = "pass" if mark >= 50 else "FAIL"
    print(f"  {name:<6} {mark:>3}  {result}")

assert (total, passed, best, best_name) == (343, 4, 91, "Dineo")
assert round(average, 1) == 68.6
