# Lecture 11 - solutions to the exercises.
# Run:  python lectures/11-dictionaries/solutions.py

# Exercise 1 - letter frequency
letters = {}
for ch in "Hello World".lower():
    if ch != " ":
        letters[ch] = letters.get(ch, 0) + 1
print(f"Exercise 1: {letters}")
assert letters == {"h": 1, "e": 1, "l": 3, "o": 2, "w": 1, "r": 1, "d": 1}

# Exercise 2 - invert a dictionary (works because the values are unique)
original = {"a": 1, "b": 2, "c": 3}
inverted = {}
for key, value in original.items():
    inverted[value] = key
print(f"Exercise 2: {original} -> {inverted}")
assert inverted == {1: "a", 2: "b", 3: "c"}

# Exercise 3 - stock updates
stock = {"apples": 10, "pears": 4}
updates = [("apples", -3), ("bananas", 12), ("pears", -4), ("bananas", -2)]
for product, change in updates:
    stock[product] = stock.get(product, 0) + change
print(f"Exercise 3: {stock}")
assert stock == {"apples": 7, "pears": 0, "bananas": 10}

# Exercise 4 - group by first letter
fruits = ["apple", "avocado", "banana", "blueberry", "cherry"]
groups = {}
for fruit in fruits:
    groups.setdefault(fruit[0], []).append(fruit)
print(f"Exercise 4: {groups}")
assert groups == {"a": ["apple", "avocado"], "b": ["banana", "blueberry"], "c": ["cherry"]}

# Exercise 5 - most common word
sentence = "to be or not to be that is the question to ask"
counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1
best = max(counts, key=counts.get)  # the key whose count is largest
print(f"Exercise 5: {best!r} appears {counts[best]} times")
assert (best, counts[best]) == ("to", 3)

# Exercise 6 - sales per region
sales = [
    {"region": "Western Cape", "amount": 1200},
    {"region": "Gauteng", "amount": 3400},
    {"region": "Western Cape", "amount": 800},
    {"region": "KwaZulu-Natal", "amount": 1500},
    {"region": "Gauteng", "amount": 600},
]
totals = {}
for sale in sales:
    totals[sale["region"]] = totals.get(sale["region"], 0) + sale["amount"]
print("Exercise 6")
for region, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
    print(f"  {region:<14} R{total:>6,}")
assert totals == {"Western Cape": 2000, "Gauteng": 4000, "KwaZulu-Natal": 1500}

print("\nAll lecture 11 solutions check out.")
