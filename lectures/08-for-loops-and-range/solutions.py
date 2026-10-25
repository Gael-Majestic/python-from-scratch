# Lecture 8 - solutions to the exercises.
# Run:  python lectures/08-for-loops-and-range/solutions.py

# Exercise 1 - FizzBuzz
print("Exercise 1")
words = []
for n in range(1, 31):
    if n % 15 == 0:  # test "both" first: a multiple of 15 is also a multiple of 3 and of 5
        word = "FizzBuzz"
    elif n % 3 == 0:
        word = "Fizz"
    elif n % 5 == 0:
        word = "Buzz"
    else:
        word = str(n)
    words.append(word)
print("  " + " ".join(words))
assert words[14] == "FizzBuzz" and words[2] == "Fizz" and words[4] == "Buzz" and words[0] == "1"

# Exercise 2 - factorial
factorial = 1  # start at 1, the neutral value for multiplication
for k in range(1, 11):
    factorial *= k
print(f"\nExercise 2: 10! = {factorial:,}")
assert factorial == 3_628_800

# Exercise 3 - vowels
sentence = "Programming in Python is fun"
vowels = 0
for letter in sentence.lower():
    if letter in "aeiou":
        vowels += 1
print(f"\nExercise 3: {vowels} vowels in {sentence!r}")
assert vowels == 7

# Exercise 4 - pyramid
print("\nExercise 4")
rows = 5
lines = []
for row in range(1, rows + 1):
    stars = 2 * row - 1  # 1, 3, 5, 7, 9
    spaces = rows - row  # 4, 3, 2, 1, 0
    lines.append(" " * spaces + "*" * stars)
for line in lines:
    print("  " + line)
assert lines[0] == "    *" and lines[-1] == "*********"

# Exercise 5 - primes below 50
primes = []
for n in range(2, 50):
    for divisor in range(2, n):
        if n % divisor == 0:
            break  # found a divisor: n is not prime
    else:
        primes.append(n)  # the inner loop never hit break: no divisor, so prime
print(f"\nExercise 5: {primes}")
assert primes == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

# Exercise 6 - ranking
names = ["Amara", "Ben", "Chen", "Dineo", "Erik"]
marks = [67, 82, 45, 91, 58]
print("\nExercise 6")
ranking = sorted(zip(marks, names), reverse=True)  # pairs (mark, name), highest mark first
for position, (mark, name) in enumerate(ranking, start=1):
    print(f"  {position}. {name:<6} {mark}")
assert ranking[0] == (91, "Dineo") and ranking[-1] == (45, "Chen")

print("\nAll lecture 8 solutions check out.")
