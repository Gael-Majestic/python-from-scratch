# Lecture 15 - naive recursion repeats work; memoisation remembers answers.
# Run:  python lectures/15-recursion/examples/fibonacci_memo.py

from functools import lru_cache

calls = 0


def fib_naive(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


memo_calls = 0
memo = {}  # remembered answers: n -> fib(n)


def fib_memo(n):
    global memo_calls
    memo_calls += 1
    if n in memo:
        return memo[n]  # already computed: just look it up
    result = n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)
    memo[n] = result
    return result


print(f"{'n':>3}  {'fib(n)':>8}  {'naive calls':>12}  {'memoised calls':>15}")
for n in [5, 10, 20, 25]:
    calls = 0
    value = fib_naive(n)
    memo.clear()
    memo_calls = 0
    assert fib_memo(n) == value
    print(f"{n:>3}  {value:>8,}  {calls:>12,}  {memo_calls:>15}")

print("\nThe naive version roughly doubles its calls for every step of n;")
print("the memoised version computes each fib(k) once.")


@lru_cache(maxsize=None)  # the standard library does the remembering for us
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(f"\nWith functools.lru_cache: fib(100) = {fib(100):,}  (instant)")
print(f"cache statistics: {fib.cache_info()}")

assert fib(100) == 354224848179261915075 and fib.cache_info().misses == 101
