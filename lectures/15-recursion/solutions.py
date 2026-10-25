# Lecture 15 - solutions to the exercises.
# Run:  python lectures/15-recursion/solutions.py


# Exercise 1 - sum of digits
def sum_digits(n):
    if n < 10:
        return n  # base case: a single digit
    return n % 10 + sum_digits(n // 10)  # last digit + sum of the other digits


print(f"Exercise 1: sum_digits(4732) = {sum_digits(4732)}")
assert sum_digits(4732) == 16 and sum_digits(0) == 0 and sum_digits(9) == 9


# Exercise 2 - reverse a string
def reverse(s):
    if len(s) <= 1:
        return s  # base case: empty or one character
    return reverse(s[1:]) + s[0]


print(f"Exercise 2: reverse('recursion') = {reverse('recursion')!r}")
assert reverse("recursion") == "noisrucer" and reverse("") == ""

# Exercise 3 - fast power
multiplications = 0


def power(base, exponent):
    global multiplications
    if exponent == 0:
        return 1
    half = power(base, exponent // 2)  # solve a problem HALF the size
    multiplications += 1
    if exponent % 2 == 0:
        return half * half
    multiplications += 1
    return half * half * base  # odd exponent: one extra factor


result = power(2, 1000)
print(
    f"Exercise 3: power(2, 1000) has {len(str(result))} digits, using about {multiplications} multiplications"
)
assert result == 2**1000 and multiplications < 25


# Exercise 4 - count in a nested list
def count(nested, target):
    total = 0
    for item in nested:
        if isinstance(item, list):
            total += count(item, target)
        elif item == target:
            total += 1
    return total


data = [1, [2, 1, [1, 3]], [[1]], 4]
print(f"Exercise 4: count({data}, 1) = {count(data, 1)}")
assert count(data, 1) == 4 and count([], 1) == 0


# Exercise 5 - palindrome
def is_palindrome(word):
    if len(word) <= 1:
        return True  # base case
    if word[0] != word[-1]:
        return False
    return is_palindrome(word[1:-1])  # the middle part


print(f"Exercise 5: racecar {is_palindrome('racecar')}, python {is_palindrome('python')}")
assert is_palindrome("racecar") and is_palindrome("") and not is_palindrome("python")


# Exercise 6 - explain and fix
# There is no base case: when items becomes [], items[0] raises IndexError.
# (With a longer list it may first reach RecursionError.) Add the base case for the empty list.
def total(items):
    if not items:
        return 0  # base case: the sum of an empty list is 0
    return items[0] + total(items[1:])


print(f"Exercise 6: total([3, 4, 5]) = {total([3, 4, 5])}")
assert total([3, 4, 5]) == 12 and total([]) == 0

print("\nAll lecture 15 solutions check out.")
