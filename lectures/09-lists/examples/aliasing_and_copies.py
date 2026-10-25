# Lecture 9 - two names on one list, and real copies.
# Run:  python lectures/09-lists/examples/aliasing_and_copies.py

import copy

a = [1, 2, 3]
b = a  # NOT a copy: b is tied to the same list
b.append(4)
print("b = a, then b.append(4):")
print(f"  a = {a}")
print(f"  b = {b}")
print(f"  a is b: {a is b}   (one list, two names)")
assert a == [1, 2, 3, 4]

c = a.copy()  # a real (shallow) copy: a new list with the same items
c.append(5)
print("\nc = a.copy(), then c.append(5):")
print(f"  a = {a}")
print(f"  c = {c}")
print(f"  a is c: {a is c}   (two separate lists)")
assert a == [1, 2, 3, 4] and c == [1, 2, 3, 4, 5]

print("\n== compares contents, is compares identity:")
d = [1, 2, 3, 4]
print(f"  a == d: {a == d}   (same contents)")
print(f"  a is d: {a is d}  (different lists)")

print("\nNumbers behave differently because they cannot be changed in place:")
x = 10
y = x
y = y + 1  # makes a NEW number and re-ties y; x is untouched
print(f"  x = {x}, y = {y}")

print("\nA function receives the same list, not a copy:")


def add_bonus(scores):
    scores.append(100)  # changes the caller's list (functions are lecture 12)


my_scores = [50, 60]
add_bonus(my_scores)
print(f"  after add_bonus(my_scores): {my_scores}")
assert my_scores == [50, 60, 100]

print("\nShallow versus deep copies of a list of lists:")
grid = [[1, 2], [3, 4]]
shallow = grid.copy()
deep = copy.deepcopy(grid)
grid[0][0] = 99
print("  after grid[0][0] = 99:")
print(f"    grid    = {grid}")
print(f"    shallow = {shallow}   (the rows are still shared!)")
print(f"    deep    = {deep}     (fully independent)")
assert shallow[0][0] == 99 and deep[0][0] == 1
