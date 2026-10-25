# Lecture 7 - guess the number: the computer plays against itself.
#
# The secret is a whole number from 1 to 100. After each guess the "player" is told "higher" or
# "lower". A smart guesser always picks the middle of the numbers still possible, so every answer
# rules out half of them. We do not know in advance how many guesses it will take, so we use while.
#
# Run:  python lectures/07-while-loops/examples/guess_the_number.py

worst_case = 0
for secret in [37, 1, 100, 64]:
    low, high = 1, 100  # the secret is somewhere in low..high
    guesses = 0
    print(f"Secret: {secret}")
    while True:
        guess = (low + high) // 2  # the middle of what is still possible
        guesses += 1
        if guess == secret:
            print(f"  guess {guesses}: {guess:>3}  correct!")
            break
        elif guess < secret:
            print(f"  guess {guesses}: {guess:>3}  higher  (now {guess + 1}..{high})")
            low = guess + 1
        else:
            print(f"  guess {guesses}: {guess:>3}  lower   (now {low}..{guess - 1})")
            high = guess - 1
    worst_case = max(worst_case, guesses)
    print()

print(f"Never more than {worst_case} guesses for 100 numbers: each answer halves what is left.")
print("(100 -> 50 -> 25 -> 13 -> 7 -> 4 -> 2 -> 1: at most 7 guesses. This is binary search, lecture 14.)")
assert worst_case <= 7
