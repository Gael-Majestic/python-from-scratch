# Lecture 6 - an if/elif/else chain, and what goes wrong when the branches are in the wrong order.
# Run:  python lectures/06-making-decisions/examples/grades.py

print("Correct order (most demanding condition first):")
results_right = {}
for mark in [92, 75, 74, 60, 59, 50, 49, 0]:
    if mark >= 75:
        symbol = "A"
    elif mark >= 60:  # we only get here if mark >= 75 was False
        symbol = "B"
    elif mark >= 50:
        symbol = "C"
    else:
        symbol = "F"
    results_right[mark] = symbol
    print(f"  mark {mark:>3} -> {symbol}")

print("\nWrong order (the easiest condition first):")
results_wrong = {}
for mark in [92, 75, 74, 60, 59, 50, 49, 0]:
    if mark >= 50:
        symbol = "C"
    elif mark >= 60:  # can never be reached: any mark >= 60 is also >= 50
        symbol = "B"
    elif mark >= 75:  # can never be reached either
        symbol = "A"
    else:
        symbol = "F"
    results_wrong[mark] = symbol
    flag = "   <- wrong!" if symbol != results_right[mark] else ""
    print(f"  mark {mark:>3} -> {symbol}{flag}")

print("\nNotice the marks we tested: 75/74, 60/59, 50/49 are the BOUNDARIES, where bugs hide.")

assert results_right == {92: "A", 75: "A", 74: "B", 60: "B", 59: "C", 50: "C", 49: "F", 0: "F"}
assert results_wrong[92] == "C"
