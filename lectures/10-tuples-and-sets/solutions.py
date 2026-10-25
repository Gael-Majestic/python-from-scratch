# Lecture 10 - solutions to the exercises.
# Run:  python lectures/10-tuples-and-sets/solutions.py

# Exercise 1 - rotate three values
a, b, c = 1, 2, 3
a, b, c = b, c, a
print(f"Exercise 1: a = {a}, b = {b}, c = {c}")
assert (a, b, c) == (2, 3, 1)

# Exercise 2 - min and max in one pass
numbers = [23, 7, 42, 15]
lowest = highest = numbers[0]
for n in numbers[1:]:
    if n < lowest:
        lowest = n
    if n > highest:
        highest = n
result = (lowest, highest)
low, high = result
print(f"Exercise 2: {result} -> low {low}, high {high}")
assert result == (7, 42)

# Exercise 3 - mutual friends
thandi = ["Ben", "Chen", "Dineo", "Erik"]
amara = ["Chen", "Farah", "Erik", "Gugu"]
shared = sorted(set(thandi) & set(amara))
only_thandi = sorted(set(thandi) - set(amara))
print(f"Exercise 3: shared {shared}, only Thandi's {only_thandi}")
assert shared == ["Chen", "Erik"] and only_thandi == ["Ben", "Dineo"]

# Exercise 4 - distinct words
text = "The cat and the hat and the bat"
distinct = set(text.lower().split())
print(f"Exercise 4: {len(distinct)} distinct words: {sorted(distinct)}")
assert len(distinct) == 5

# Exercise 5 - any duplicates? A set drops duplicates, so it is shorter if there were any.
for values in ([1, 2, 3], [1, 2, 2, 3]):
    has_duplicates = len(set(values)) < len(values)
    print(f"Exercise 5: {values} has duplicates: {has_duplicates}")
assert len(set([1, 2, 2, 3])) < 4 and not len(set([1, 2, 3])) < 3

# Exercise 6 - choosing
choices = {
    "(a) RGB colour (255, 128, 0)": "tuple: a fixed record of three parts",
    "(b) IDs of students who submitted": "set: unique, and 'has X submitted?' must be fast",
    "(c) songs in a playlist": "list: ordered, changes, the same song may appear twice",
    "(d) latitude/longitude": "tuple: one location made of two fixed parts",
    "(e) tags on a blog post": "set: unique, order does not matter",
}
print("Exercise 6")
for situation, answer in choices.items():
    print(f"  {situation:<36} {answer}")

print("\nAll lecture 10 solutions check out.")
