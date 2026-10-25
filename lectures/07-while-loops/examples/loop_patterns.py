# Lecture 7 - the classic while-loop patterns.
# Run:  python lectures/07-while-loops/examples/loop_patterns.py

# Counter: how many times can 100 be halved (whole numbers) before reaching 1?
n = 100
steps = 0
while n > 1:
    n = n // 2
    steps += 1
print(f"Counter:     100 can be halved {steps} times before reaching 1")

# Accumulator: 1 + 2 + ... + 100
total = 0
k = 1
while k <= 100:
    total += k
    k += 1
print(f"Accumulator: 1 + 2 + ... + 100 = {total}")

# Run until a goal: years for money to double at 8% interest
balance = 10_000.0
years = 0
while balance < 20_000:
    balance *= 1.08
    years += 1
print(f"Goal:        R10,000 at 8% a year doubles after {years} years (R{balance:,.2f})")

# Sentinel: add numbers until the user types 0.
# A list holds several values in order (lecture 9); typed[i] is the i-th value.
typed = ["12", "30", "8", "0", "99"]  # what the user would type, one input() call each
i = 0
running_total = 0
value = typed[i]  # = input("Number (0 to stop): ")
while value != "0":
    running_total += int(value)
    i += 1
    value = typed[i]  # = input("Number (0 to stop): ")
print(f"Sentinel:    the user typed {typed[: i + 1]}; total before the 0 = {running_total}")

# Input validation: ask until the answer is a whole number from 1 to 10.
answers = ["seven", "15", "", "7"]
attempt = 0
answer = answers[attempt]
while not (answer.isdigit() and 1 <= int(answer) <= 10):
    print(f"Validation:  {answer!r} is not a whole number from 1 to 10, asking again")
    attempt += 1
    answer = answers[attempt]
print(f"Validation:  accepted {answer!r} after {attempt + 1} attempts")

assert (steps, total, years, running_total, answer) == (6, 5050, 10, 50, "7")
