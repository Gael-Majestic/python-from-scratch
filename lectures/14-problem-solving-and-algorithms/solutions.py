# Lecture 14 - solutions to the exercises.
# Run:  python lectures/14-problem-solving-and-algorithms/solutions.py


# Exercise 1 - count_long_words, with the method
# Examples: ("a bb ccc dddd", 2) -> 2 ("ccc", "dddd");  ("", 3) -> 0;  ("hello", 5) -> 0 (not LONGER)
# Pseudocode:
#   count = 0
#   for each word in the text split into words:
#       if the word has more than n letters: add 1 to count
#   answer is count
def count_long_words(text, n):
    count = 0
    for word in text.split():
        if len(word) > n:
            count += 1
    return count


assert count_long_words("a bb ccc dddd", 2) == 2
assert count_long_words("", 3) == 0
assert count_long_words("hello", 5) == 0
print(f"Exercise 1: {count_long_words('the quick brown fox jumps', 4)} words longer than 4 letters")


# Exercise 2 - is_sorted
def is_sorted(items):
    for i in range(len(items) - 1):  # compare each item with the next one
        if items[i] > items[i + 1]:
            return False  # one pair out of order is enough
    return True  # no pair out of order (also true for [] and [x])


for items in ([], [5], [1, 2, 2, 3], [3, 1]):
    print(f"Exercise 2: is_sorted({items}) = {is_sorted(items)}")
assert is_sorted([]) and is_sorted([5]) and is_sorted([1, 2, 2, 3]) and not is_sorted([3, 1])


# Exercise 3 - binary search
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


data = [3, 8, 15, 22, 40, 41, 77]
assert all(binary_search(data, value) == index for index, value in enumerate(data))
assert binary_search(data, 1) == binary_search(data, 30) == binary_search(data, 100) == -1
assert binary_search([], 5) == -1
print(f"Exercise 3: binary_search({data}, 41) = {binary_search(data, 41)}")


# Exercise 4 - has_duplicate in O(n)
def has_duplicate(items):
    seen = set()
    for item in items:
        if item in seen:  # fast: set membership (lecture 10)
            return True
        seen.add(item)
    return False


assert has_duplicate([4, 1, 7, 1]) and not has_duplicate([4, 1, 7]) and not has_duplicate([])
print(f"Exercise 4: has_duplicate([4, 1, 7, 1]) = {has_duplicate([4, 1, 7, 1])}")


# Exercise 5 - debugging
# Printing count inside the loop shows it is always 1: "count = 1" should be "count += 1".
# Then total / len(numbers) divides by ALL numbers, not by the positive ones: divide by count.
# Edge case: no positive numbers -> count is 0 -> return 0 instead of dividing by zero.
def average_of_positives(numbers):
    total = 0
    count = 0
    for n in numbers:
        if n > 0:
            total += n
            count += 1
    if count == 0:
        return 0
    return total / count


assert average_of_positives([4, -2, 8, -6]) == 6
assert average_of_positives([-1, -2]) == 0 and average_of_positives([]) == 0
print(f"Exercise 5: average_of_positives([4, -2, 8, -6]) = {average_of_positives([4, -2, 8, -6])}")

# Exercise 6 - counting steps
# For i = 0 the inner loop runs 0 times, for i = 1 once, ..., for i = 99 it runs 99 times.
# Total = 0 + 1 + ... + 99 = 99 * 100 / 2 = 4950: about n*n/2, so O(n^2).
n = 100
steps = 0
for i in range(n):
    for _j in range(i):
        steps += 1
print(f"Exercise 6: {steps} steps for n = {n}")
assert steps == 4950 == n * (n - 1) // 2

print("\nAll lecture 14 solutions check out.")
