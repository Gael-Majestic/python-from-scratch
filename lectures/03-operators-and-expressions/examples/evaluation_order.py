# Lecture 3 - the order in which Python evaluates an expression.
# Run:  python lectures/03-operators-and-expressions/examples/evaluation_order.py

print("2 + 3 * 4 ** 2, evaluated the way Python does it:")
step1 = 4**2  # ** has the highest priority (after parentheses)
print(f"  step 1:  4 ** 2       = {step1}")
step2 = 3 * step1  # then *
print(f"  step 2:  3 * {step1}      = {step2}")
step3 = 2 + step2  # then +
print(f"  step 3:  2 + {step2}      = {step3}")
print(f"  Python's answer:      {2 + 3 * 4**2}")
assert step3 == 2 + 3 * 4**2 == 50

print("\nParentheses change the order:")
expressions = ["2 + 3 * 4", "(2 + 3) * 4", "10 - 4 - 3", "10 - (4 - 3)", "2 ** 3 ** 2", "(2 ** 3) ** 2"]
for text in expressions:
    print(f"  {text:<14} = {eval(text)}")

print("\nNotes:")
print("  10 - 4 - 3 is worked out left to right: (10 - 4) - 3 = 3")
print("  2 ** 3 ** 2 is worked out RIGHT to left: 2 ** (3 ** 2) = 2 ** 9 = 512")

print("\nComparisons come after arithmetic, and/or come last:")
price, budget = 120, 150
print(f"  price * 1.15 <= budget and budget > 0  ->  {price * 1.15 <= budget and budget > 0}")

assert eval("10 - 4 - 3") == 3 and eval("2 ** 3 ** 2") == 512 and eval("(2 ** 3) ** 2") == 64
