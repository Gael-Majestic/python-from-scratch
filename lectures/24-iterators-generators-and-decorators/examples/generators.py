# Lecture 24 - generators: pausing functions, lazy pipelines, infinite sequences.
# Run:  python lectures/24-iterators-generators-and-decorators/examples/generators.py

import itertools


def countdown(n):
    print("    [generator] starting")
    while n > 0:
        print(f"    [generator] about to yield {n}")
        yield n  # hand out n and pause here
        print(f"    [generator] resumed after yielding {n}")
        n -= 1
    print("    [generator] finished")


print("Calling countdown(2) does not run it yet:")
gen = countdown(2)
print(f"  gen = {gen!r}")
print("\nNow we ask for values one at a time:")
for value in gen:
    print(f"  [caller] received {value}")

print("\nA lazy pipeline over log lines (each stage handles one line at a time):")
log = [
    "08:00:01 INFO server started",
    "08:00:05 ERROR database unreachable",
    "08:01:10 INFO request /home",
    "08:02:33 ERROR disk almost full",
    "08:03:00 INFO request /about",
]
pulled = []


def read_lines(lines):
    for line in lines:
        pulled.append(line[:8])  # record which lines were read, to show the laziness
        yield line


def errors_only(lines):
    for line in lines:
        if " ERROR " in line:
            yield line


def messages(lines):
    for line in lines:
        yield line.split(" ", 2)[2]


pipeline = messages(errors_only(read_lines(log)))
first = next(pipeline)
print(f"  first error message: {first!r}")
print(f"  lines read so far:   {pulled}   <- only as many as needed")
rest = list(pipeline)
print(f"  remaining messages:  {rest}")


def fibonacci():
    a, b = 0, 1
    while True:  # infinite: fine, as long as the caller stops asking
        yield a
        a, b = b, a + b


first_ten = list(itertools.islice(fibonacci(), 10))
print(f"\nThe first 10 values of an infinite generator: {first_ten}")
big = next(x for x in fibonacci() if x > 1_000_000)
print(f"The first Fibonacci number above a million: {big:,}")

assert first == "database unreachable" and pulled[:2] == ["08:00:01", "08:00:05"]
assert rest == ["disk almost full"] and first_ten[-1] == 34 and big == 1_346_269
