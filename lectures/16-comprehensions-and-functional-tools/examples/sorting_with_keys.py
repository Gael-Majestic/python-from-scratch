# Lecture 16 - sorted, min and max with a key function, and lambda.
# Run:  python lectures/16-comprehensions-and-functional-tools/examples/sorting_with_keys.py

words = ["banana", "Kiwi", "apple", "fig"]
print(f"words:                       {words}")
print(f"sorted(words):               {sorted(words)}   (capitals sort before lowercase)")
print(f"sorted(words, key=str.lower): {sorted(words, key=str.lower)}")
print(f"sorted(words, key=len):      {sorted(words, key=len)}")
print(f"max(words, key=len):         {max(words, key=len)!r}")

students = [("Amara", 82), ("Ben", 67), ("Chen", 91), ("Dineo", 82)]
print(f"\nstudents: {students}")


def mark_of(student):
    return student[1]


by_mark = sorted(students, key=mark_of, reverse=True)
by_mark_lambda = sorted(students, key=lambda s: s[1], reverse=True)  # the same, without a name
print(f"by mark, highest first: {by_mark}")
assert by_mark == by_mark_lambda

# Several criteria: a key that returns a tuple. Mark high->low (negate it), then name A->Z.
ranked = sorted(students, key=lambda s: (-s[1], s[0]))
print(f"by mark, then name:     {ranked}")
print(f"best student:           {max(students, key=lambda s: s[1])}")

products = [
    {"name": "Kettle", "category": "kitchen", "price": 499},
    {"name": "Mouse", "category": "office", "price": 249},
    {"name": "Toaster", "category": "kitchen", "price": 649},
    {"name": "Desk lamp", "category": "office", "price": 399},
]
print("\nproducts by category A-Z, then price high-low:")
for p in sorted(products, key=lambda p: (p["category"], -p["price"])):
    print(f"  {p['category']:<8} {p['name']:<10} R{p['price']}")

print("\nA function is a value: it can be stored and passed around")
operations = {"double": lambda x: x * 2, "square": lambda x: x * x, "negate": lambda x: -x}
for name, function in operations.items():
    print(f"  {name}(7) = {function(7)}")

assert ranked == [("Chen", 91), ("Amara", 82), ("Dineo", 82), ("Ben", 67)]
assert sorted(words, key=len)[0] == "fig"
