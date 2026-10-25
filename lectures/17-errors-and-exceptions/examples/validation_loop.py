# Lecture 17 - keep asking until the input is valid.
#
# In a real program:   text = input("Mark (0-100): ")
# Here the user's answers are listed so the example runs by itself.
#
# Run:  python lectures/17-errors-and-exceptions/examples/validation_loop.py

answers = iter(["eighty", "", "105", "-3", "7.5", "78"])  # iter() hands them out one at a time

attempts = 0
while True:
    text = next(answers)  # = input("Mark (0-100): ")
    attempts += 1
    print(f"Mark (0-100): {text}")
    try:
        mark = int(text)
    except ValueError:
        print("  That is not a whole number. Try again.")
        continue  # back to the top of the loop
    if 0 <= mark <= 100:
        break  # valid: leave the loop
    print("  The mark must be between 0 and 100. Try again.")

print(f"\nAccepted {mark} after {attempts} attempts.")
assert (mark, attempts) == (78, 6)
