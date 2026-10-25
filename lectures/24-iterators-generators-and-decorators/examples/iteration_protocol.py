# Lecture 24 - what a for loop really does.
# Run:  python lectures/24-iterators-generators-and-decorators/examples/iteration_protocol.py

marks = [67, 82, 91]
iterator = iter(marks)  # ask the iterable for an iterator
print(f"iter(marks) gives {iterator!r}")
print(f"next(iterator) = {next(iterator)}")
print(f"next(iterator) = {next(iterator)}")
print(f"next(iterator) = {next(iterator)}")
try:
    next(iterator)
except StopIteration:
    print("next(iterator) -> StopIteration (no more values: this is how a for loop knows to stop)")

print("\nA for loop, written out as the while loop Python actually runs:")
collected = []
iterator = iter(marks)
while True:
    try:
        mark = next(iterator)
    except StopIteration:
        break
    collected.append(mark)
    print(f"  got {mark}")


class Countdown:
    """An iterable object: each for loop gets a fresh countdown from start to 1."""

    def __init__(self, start):
        self.start = start

    def __iter__(self):
        n = self.start
        while n > 0:
            yield n  # __iter__ written as a generator (section 3 of the lecture)
            n -= 1


print("\nOur own iterable class works in for loops, list(), sum() and 'in':")
countdown = Countdown(5)
print(f"  list(Countdown(5)) = {list(countdown)}")
print(f"  sum(Countdown(5))  = {sum(countdown)}")
print(f"  3 in Countdown(5)  = {3 in countdown}")
print("  for n in Countdown(3):", " ".join(str(n) for n in Countdown(3)))

print("\nAn iterator remembers its position; it is used up after one pass:")
it = iter([1, 2, 3])
print(f"  first list(it):  {list(it)}")
print(f"  second list(it): {list(it)}")

assert collected == marks and list(Countdown(5)) == [5, 4, 3, 2, 1] and sum(Countdown(5)) == 15
