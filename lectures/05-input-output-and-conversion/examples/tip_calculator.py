# Lecture 5 - a complete small program: input, convert, calculate, output.
#
# Plan:
#   in:   bill amount (rand), tip percentage
#   out:  tip and total, in rand with two decimals
#   how:  tip = bill * percent / 100, total = bill + tip
#
# The real program would read:
#   bill_text = input("Bill amount (R): ")
#   percent_text = input("Tip percentage: ")
# We run it for three pretend users instead.
#
# Run:  python lectures/05-input-output-and-conversion/examples/tip_calculator.py

pretend_users = [("350", "10"), ("1249.90", "15"), (" 88.5 ", "12.5")]

for bill_text, percent_text in pretend_users:
    print(f"Bill amount (R): {bill_text}")
    print(f"Tip percentage: {percent_text}")

    # 1. convert, right where the input comes in
    bill = float(bill_text)
    percent = float(percent_text)

    # 2. calculate
    tip = bill * percent / 100
    total = bill + tip

    # 3. output
    print(f"  Tip:   R{tip:>9,.2f}")
    print(f"  Total: R{total:>9,.2f}")
    print()

assert round(float("350") * 10 / 100, 2) == 35.0
assert round(float("88.5") * 12.5 / 100, 2) == 11.06  # spaces around " 88.5 " are fine for float()
