# Lecture 14 - selection sort, pass by pass, and how its work grows.
# Run:  python lectures/14-problem-solving-and-algorithms/examples/selection_sort.py


def selection_sort(items, show=False):
    """Sort a copy of items; return (sorted list, number of comparisons)."""
    items = items.copy()  # do not change the caller's list
    comparisons = 0
    for start in range(len(items) - 1):
        smallest = start
        for i in range(start + 1, len(items)):  # find the smallest of the unsorted part
            comparisons += 1
            if items[i] < items[smallest]:
                smallest = i
        items[start], items[smallest] = items[smallest], items[start]  # swap it to the front
        if show:
            done, rest = items[: start + 1], items[start + 1 :]
            print(f"  pass {start + 1}: {done} | {rest}")
    return items, comparisons


print("Sorting [29, 10, 14, 37, 13] (the part left of | is finished):")
result, _ = selection_sort([29, 10, 14, 37, 13], show=True)
print(f"  result: {result}")

print("\nHow the work grows (n items -> about n*n/2 comparisons):")
print(f"{'n':>6}  {'comparisons':>12}  {'n*n/2':>8}")
for n in [10, 100, 1000]:
    numbers = list(range(n, 0, -1))  # worst order: backwards
    _, comparisons = selection_sort(numbers)
    print(f"{n:>6}  {comparisons:>12,}  {n * n // 2:>8,}")

print("\n10 times more items -> about 100 times more work. Use sorted() in real programs.")
assert result == [10, 13, 14, 29, 37]
assert selection_sort(list(range(100, 0, -1)))[0] == sorted(range(100, 0, -1))
assert selection_sort(list(range(1000)))[1] == 1000 * 999 // 2
