# Lecture 2 - a trace table, produced by the computer.
#
# We run the swap from the lecture one line at a time and print the value of every variable after
# each line: exactly the table you would draw on paper.
#
# Run:  python lectures/02-values-types-and-variables/examples/trace_table.py

lines = [
    "a = 3",
    "b = 4",
    "a = a + b",
    "b = a - b",
    "a = a - b",
]

variables = {}  # we let each line create and change variables in this dictionary
print(f"{'line':<12}{'a':>4}{'b':>4}")
print("-" * 20)
for line in lines:
    exec(line, {}, variables)  # run one line of Python
    a = variables.get("a", "")
    b = variables.get("b", "")
    print(f"{line:<12}{a!s:>4}{b!s:>4}")

print("\nThe values of a and b have been swapped. Python's own way: a, b = b, a")
a, b = 3, 4
a, b = b, a
print(f"a = {a}, b = {b}")

assert variables == {"a": 4, "b": 3}
assert (a, b) == (4, 3)
