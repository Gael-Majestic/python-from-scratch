# Lecture 1 - solutions to the exercises.
# Run:  python lectures/01-getting-started/solutions.py
#
# Each solution is followed by a check: we capture what it printed and compare it with what we
# expect. You do not need to understand the checking code yet; read the solutions.

import contextlib
import io


def captured(code):
    """Run some code and return everything it printed, as one string."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code()
    return buffer.getvalue()


# Exercise 1 - name card
def name_card():
    print("**************************")
    print("* Kalala Gael Kapia      *")
    print("* MTech IT               *")
    print("* Cape Town              *")
    print("**************************")


# Exercise 2 - one print call, with sep
def date():
    print(25, 10, 2026, sep="/")


# Exercise 3 - progress bar with end
def progress():
    print("Downloading", end="")
    print(".", end="")
    print(".", end="")
    print(".", end="")
    print(".", end="")
    print(".", end=" ")
    print("complete")


# Exercise 4 - fixed lines
#   print("Python is fun)   -> SyntaxError: the closing quote is missing
#   Print("Hello")          -> NameError: Python is case-sensitive, it is print
#   print(Hello)            -> NameError: without quotes, Hello is a name, not text
#   print("Total:" 10)      -> SyntaxError: the comma between the arguments is missing
def fixed_lines():
    print("Python is fun")
    print("Hello")
    print("Hello")
    print("Total:", 10)


for exercise in (name_card, date, progress, fixed_lines):
    print(f"--- {exercise.__name__}")
    exercise()

card = captured(name_card).splitlines()
assert len(card) == 5 and card[0] == card[-1] == "*" * 26
assert captured(date) == "25/10/2026\n"
assert captured(progress) == "Downloading..... complete\n"
assert captured(fixed_lines).splitlines() == ["Python is fun", "Hello", "Hello", "Total: 10"]
print("\nAll lecture 1 solutions check out.")
