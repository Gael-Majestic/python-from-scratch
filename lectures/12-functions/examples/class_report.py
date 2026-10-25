# Lecture 12 - a program built from small functions (decomposition).
#
#   make_report(students)
#     -> report_line(name, marks)
#          -> average(marks)
#          -> symbol(mark)
#
# Run:  python lectures/12-functions/examples/class_report.py


def average(numbers):
    """Return the arithmetic mean of a non-empty list of numbers."""
    return sum(numbers) / len(numbers)


def symbol(mark):
    """Return the letter symbol for a mark from 0 to 100."""
    if mark >= 75:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    return "F"  # only reached when no return above ran


def report_line(name, marks):
    """Return one formatted report line for one student."""
    avg = average(marks)
    return f"{name:<8}{avg:6.1f}  {symbol(avg)}"


def make_report(students):
    """Return the whole report as a list of lines, given a dict of name -> list of marks."""
    lines = [f"{'name':<8}{'avg':>6}  sym", "-" * 19]
    for name, marks in students.items():
        lines.append(report_line(name, marks))
    return lines


students = {
    "Amara": [72, 85, 90],
    "Ben": [55, 61, 48],
    "Chen": [91, 88, 95],
    "Dineo": [40, 52, 45],
}

# The functions compute; only this part prints.
for line in make_report(students):
    print(line)

print("\nEach small function can be checked on its own:")
print(f"  average([1, 2, 3]) = {average([1, 2, 3])}")
print(f"  symbol(75) = {symbol(75)!r}, symbol(74.9) = {symbol(74.9)!r}")
print("\nhelp() shows a function's docstring:")
help(symbol)

assert average([72, 85, 90]) == 82.33333333333333 and symbol(50) == "C" and symbol(49.9) == "F"
assert report_line("Ben", [55, 61, 48]) == "Ben       54.7  C"
