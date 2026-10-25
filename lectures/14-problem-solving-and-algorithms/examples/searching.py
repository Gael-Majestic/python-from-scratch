# Lecture 14 - linear search versus binary search, counting comparisons.
# Run:  python lectures/14-problem-solving-and-algorithms/examples/searching.py


def linear_search(items, target):
    """Return (index or -1, number of comparisons). Works on any list."""
    comparisons = 0
    for index, item in enumerate(items):
        comparisons += 1
        if item == target:
            return index, comparisons
    return -1, comparisons


def binary_search(items, target):
    """Return (index or -1, number of comparisons). The list MUST be sorted."""
    low, high = 0, len(items) - 1
    comparisons = 0
    while low <= high:
        middle = (low + high) // 2
        comparisons += 1
        if items[middle] == target:
            return middle, comparisons
        elif items[middle] < target:
            low = middle + 1  # the target can only be in the right half
        else:
            high = middle - 1  # ... or in the left half
    return -1, comparisons


data = [5, 8, 12, 19, 23, 31, 37, 41, 56, 60]
print(f"Searching for 37 in {data}")
print(f"  linear: index {linear_search(data, 37)[0]} after {linear_search(data, 37)[1]} comparisons")
print(f"  binary: index {binary_search(data, 37)[0]} after {binary_search(data, 37)[1]} comparisons")

print("\nWorst case (the target is missing), for growing sorted lists:")
print(f"{'items':>12}  {'linear':>10}  {'binary':>7}")
for size in [10, 1_000, 1_000_000]:
    numbers = list(range(0, 2 * size, 2))  # sorted even numbers
    missing = -1
    _, linear_steps = linear_search(numbers, missing)
    _, binary_steps = binary_search(numbers, missing)
    print(f"{size:>12,}  {linear_steps:>10,}  {binary_steps:>7}")

print("\nBinary search on an UNSORTED list gives wrong answers:")
unsorted = [41, 5, 60, 8, 37]
wrong_answer = binary_search(unsorted, 37)[0]
print(f"  binary_search({unsorted}, 37) -> {wrong_answer}  (37 is at index {unsorted.index(37)}!)")

assert binary_search(data, 37) == (6, 4) and linear_search(data, 37) == (6, 7)
assert wrong_answer == -1
assert binary_search(list(range(0, 2_000_000, 2)), -1)[1] <= 20
assert all(binary_search(data, x)[0] == data.index(x) for x in data)
