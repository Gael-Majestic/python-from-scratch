# Lecture 9 - solutions to the exercises.
# Run:  python lectures/09-lists/solutions.py

# Exercise 1 - remove duplicates, keep the first occurrence
values = [3, 1, 3, 2, 1, 5]
unique = []
for value in values:
    if value not in unique:
        unique.append(value)
print(f"Exercise 1: {values} -> {unique}")
assert unique == [3, 1, 2, 5]

# Exercise 2 - second largest distinct value, one loop
numbers = [7, 3, 9, 9, 4]
largest = second = None
for n in numbers:
    if largest is None or n > largest:
        second = largest  # the old largest moves down to second place
        largest = n
    elif n != largest and (second is None or n > second):
        second = n
print(f"Exercise 2: largest {largest}, second largest {second}")
assert (largest, second) == (9, 7)

# Exercise 3 - rotate right by k
items = [1, 2, 3, 4, 5]
k = 2
k = k % len(items)  # rotating by 7 is the same as rotating by 2 for 5 items
rotated = items[-k:] + items[:-k]
print(f"Exercise 3: {items} rotated by {k} -> {rotated}")
assert rotated == [4, 5, 1, 2, 3]

# Exercise 4 - merge two sorted lists
left, right = [1, 4, 7, 10], [2, 3, 8]
merged = []
i = j = 0
while i < len(left) and j < len(right):  # take the smaller front item each time
    if left[i] <= right[j]:
        merged.append(left[i])
        i += 1
    else:
        merged.append(right[j])
        j += 1
merged += left[i:] + right[j:]  # one list is used up; the rest of the other is already sorted
print(f"Exercise 4: {left} + {right} -> {merged}")
assert merged == [1, 2, 3, 4, 7, 8, 10]

# Exercise 5 - transpose a table
table = [[1, 2, 3], [4, 5, 6]]
transposed = []
for col in range(len(table[0])):
    new_row = []
    for row in table:
        new_row.append(row[col])
    transposed.append(new_row)
print(f"Exercise 5: {table} -> {transposed}")
assert transposed == [[1, 4], [2, 5], [3, 6]]

# Exercise 6 - the backup bug
# backup = original does not copy: both names are tied to the same list, so changing
# original[2] changes "backup" too. Fix: copy.
original = [1, 2, 3]
backup = original.copy()
original[2] = 99
print(f"Exercise 6: original {original}, backup {backup}")
assert backup == [1, 2, 3]

print("\nAll lecture 9 solutions check out.")
