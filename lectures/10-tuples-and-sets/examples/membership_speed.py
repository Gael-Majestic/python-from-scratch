# Lecture 10 - why "x in a_set" is fast and "x in a_list" is slow for big collections.
#
# timeit runs a small piece of code many times and reports how long it took. We look for a value that
# is NOT in the collection, the worst case for a list: Python has to compare it with every item.
#
# Run:  python lectures/10-tuples-and-sets/examples/membership_speed.py

import timeit

print(f"{'items':>10}  {'list: x in L':>15}  {'set: x in S':>14}  set is faster by")
ratios = []
for size in [100, 10_000, 1_000_000]:
    numbers_list = list(range(size))
    numbers_set = set(numbers_list)
    missing = -1
    repeat = 200
    list_time = timeit.timeit(lambda: missing in numbers_list, number=repeat) / repeat  # noqa: B023
    set_time = timeit.timeit(lambda: missing in numbers_set, number=repeat) / repeat  # noqa: B023
    ratio = list_time / set_time
    ratios.append(ratio)
    print(f"{size:>10,}  {list_time * 1e6:>12.2f} us  {set_time * 1e6:>11.3f} us  {ratio:>10,.0f}x")

print("\nThe list time grows with the size (every item is checked);")
print("the set time stays about the same (hashing jumps straight to where the value would be).")
assert ratios[-1] > ratios[0] and ratios[-1] > 100
