# Lecture 14 - one problem, solved with the full method, two ways.
#
# 1. UNDERSTAND
#    Given a list of prices and a budget, is there a PAIR of different items whose prices add up to
#    exactly the budget? Return the pair, or None.
#    Examples by hand:
#      [20, 55, 35, 90], budget 90   -> (55, 35)
#      [20, 55, 35, 90], budget 100  -> None   (no pair; 90 + 10 would need a 10)
#      [45, 45], budget 90           -> (45, 45)  two DIFFERENT items that happen to cost the same
#      [90], budget 90               -> None   (one item is not a pair)      <- edge case
#      [], budget 90                 -> None                                 <- edge case
#
# 2. PLAN (pseudocode), first idea: try every pair
#      for each item i:
#          for each later item j:
#              if price i + price j == budget: answer is (price i, price j)
#      answer is None
#
#    Better idea: walk once through the list, remembering the prices seen so far in a set.
#    For each price p, the partner we need is budget - p. If we have already seen it, done.
#      seen = empty set
#      for each price p:
#          if budget - p is in seen: answer is (budget - p, p)
#          add p to seen
#      answer is None
#
# Run:  python lectures/14-problem-solving-and-algorithms/examples/two_sum.py

import random
import time


# 3. CODE
def pair_for_budget_slow(prices, budget):
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            if prices[i] + prices[j] == budget:
                return prices[i], prices[j]
    return None


def pair_for_budget_fast(prices, budget):
    seen = set()
    for price in prices:
        if budget - price in seen:
            return budget - price, price
        seen.add(price)
    return None


# 4. TEST: the examples from step 1, edge cases included, for both versions
cases = [
    ([20, 55, 35, 90], 90, (55, 35)),
    ([20, 55, 35, 90], 100, None),
    ([45, 45], 90, (45, 45)),
    ([90], 90, None),
    ([], 90, None),
]
for prices, budget, expected in cases:
    for solve in (pair_for_budget_slow, pair_for_budget_fast):
        assert solve(prices, budget) == expected, (solve.__name__, prices, budget)
print("Both versions pass all five test cases, including the edge cases.")

# 5. REVIEW: how do they scale? A worst case: no pair exists, so every possibility is checked.
print(f"\n{'items':>7}  {'nested loops':>13}  {'set':>10}")
for size in [500, 2000, 4000]:
    prices = random.Random(1).sample(range(1, 10 * size), size)
    budget = -1  # impossible budget: worst case for both
    start = time.perf_counter()
    pair_for_budget_slow(prices, budget)
    slow = time.perf_counter() - start
    start = time.perf_counter()
    pair_for_budget_fast(prices, budget)
    fast = time.perf_counter() - start
    print(f"{size:>7,}  {slow * 1000:>10.1f} ms  {fast * 1000:>7.2f} ms")
print(
    "\nDoubling the items roughly quadruples the nested-loop time (O(n^2)) but only doubles the set time (O(n))."
)
