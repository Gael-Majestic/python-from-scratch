# Lecture 7 - solutions to the exercises.
# Run:  python lectures/07-while-loops/solutions.py

# Exercise 1 - sums
total = 0
k = 1
while k <= 100:
    total += k
    k += 1
even_total = 0
k = 2
while k <= 100:
    even_total += k
    k += 2  # jump straight from one even number to the next
print(f"Exercise 1: 1..100 = {total}, even numbers 2..100 = {even_total}")
assert (total, even_total) == (5050, 2550)

# Exercise 2 - count the digits and reverse the number
number = 4732
n = number
digits = 0
reverse = 0
while n > 0:
    last = n % 10  # take the last digit
    reverse = reverse * 10 + last  # shift what we have one place left, add the digit
    n = n // 10  # drop the last digit
    digits += 1
print(f"Exercise 2: {number} has {digits} digits; reversed it is {reverse}")
assert (digits, reverse) == (4, 2374)

# Exercise 3 - Collatz
n = 27
steps = 0
highest = n
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
    if n > highest:
        highest = n
print(f"Exercise 3: from 27 it takes {steps} steps to reach 1; the highest value is {highest}")
assert (steps, highest) == (111, 9232)

# Exercise 4 - savings goal
balance = 0.0
months = 0
while balance < 10_000:
    balance = balance * 1.005 + 500  # interest on what is there, then the new deposit
    months += 1
print(f"Exercise 4: R10,000 is reached after {months} months (R{balance:,.2f})")
assert months == 20

# Exercise 5 - validation with attempts counted
typed = ["abc", "15", "7"]
attempts = 1
answer = typed[0]
while not (answer.isdigit() and 1 <= int(answer) <= 10):
    answer = typed[attempts]
    attempts += 1
print(f"Exercise 5: accepted {answer!r} after {attempts} attempts")
assert (answer, attempts) == ("7", 3)

# Exercise 6 - the bug
# When i is even, continue jumps back to the condition BEFORE i += 1 runs, so i stays 0 forever.
# Fix: change the loop variable before the continue (or avoid continue).
i = 0
odd_numbers = []  # an empty list; .append(x) adds x at the end (lists are lecture 9)
while i < 10:
    i += 1  # change first
    if i % 2 == 0:
        continue
    odd_numbers.append(i)
print(f"Exercise 6: fixed loop collects {odd_numbers}")
assert odd_numbers == [1, 3, 5, 7, 9]

print("\nAll lecture 7 solutions check out.")
