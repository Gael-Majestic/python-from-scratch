# Lecture 19 - a short tour of the standard library ("batteries included").
# Run:  python lectures/19-modules-and-the-standard-library/examples/stdlib_tour.py

import itertools
import math
import random
import statistics
from collections import Counter, defaultdict, namedtuple
from datetime import date, timedelta
from decimal import Decimal

print("math")
print(
    f"  sqrt(2) = {math.sqrt(2):.4f}, ceil(4.1) = {math.ceil(4.1)}, floor(4.9) = {math.floor(4.9)}, pi = {math.pi:.5f}"
)
print(f"  distance from (0, 0) to (3, 4) = {math.dist((0, 0), (3, 4))}")

print("\nrandom (seeded, so the 'random' results are the same on every run)")
random.seed(42)
rolls = [random.randint(1, 6) for _ in range(10)]
cards = ["A", "K", "Q", "J", "10"]
random.shuffle(cards)
print(f"  ten dice rolls: {rolls}")
print(f"  shuffled cards: {cards}, random choice: {random.choice(cards)!r}")

print("\nstatistics")
marks = [67, 82, 45, 91, 58, 74]
print(
    f"  mean {statistics.mean(marks):.2f}, median {statistics.median(marks)}, stdev {statistics.stdev(marks):.2f}"
)

print("\ndatetime")
start = date(2026, 10, 25)
deadline = date(2026, 12, 31)
print(f"  {(deadline - start).days} days from {start} to {deadline}; {deadline:%d %B %Y} is a {deadline:%A}")
print(f"  three weeks after {start}: {start + timedelta(weeks=3)}")

print("\ncollections")
words = "the cat and the hat and the bat".split()
print(f"  Counter: {Counter(words).most_common(2)}")
groups = defaultdict(list)
for student, course in [("Amara", "Python"), ("Ben", "Data"), ("Chen", "Python")]:
    groups[course].append(student)  # no need to create the list first
print(f"  defaultdict: {dict(groups)}")
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(f"  namedtuple: {p}, p.x = {p.x}, p.y = {p.y}")

print("\nitertools")
pairs = list(itertools.combinations(["Amara", "Ben", "Chen"], 2))
print(f"  all pairs: {pairs}")

print("\ndecimal: exact decimal arithmetic, for money")
print(f"  0.1 + 0.2 = {0.1 + 0.2}  but  Decimal('0.1') + Decimal('0.2') = {Decimal('0.1') + Decimal('0.2')}")

assert math.dist((0, 0), (3, 4)) == 5.0 and statistics.median(marks) == 70.5
assert (deadline - start).days == 67 and f"{deadline:%A}" == "Thursday"
assert Decimal("0.1") + Decimal("0.2") == Decimal("0.3") and len(pairs) == 3
