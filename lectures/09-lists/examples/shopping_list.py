# Lecture 9 - the common list operations on a shopping list.
# Run:  python lectures/09-lists/examples/shopping_list.py

shopping = ["bread", "milk", "eggs"]
print(f"start:                      {shopping}")

shopping.append("coffee")
print(f"append('coffee'):           {shopping}")

shopping.insert(0, "apples")
print(f"insert(0, 'apples'):        {shopping}")

shopping.extend(["rice", "milk"])
print(f"extend(['rice', 'milk']):   {shopping}")

shopping.remove("milk")  # removes the FIRST 'milk' only
print(f"remove('milk'):             {shopping}")

last = shopping.pop()
print(f"pop() returned {last!r}:      {shopping}")

shopping[1] = "brown bread"
print(f"shopping[1] = 'brown bread': {shopping}")

print(f"\n'eggs' in shopping: {'eggs' in shopping}, at index {shopping.index('eggs')}")
print(f"length: {len(shopping)}, first two: {shopping[:2]}, last: {shopping[-1]!r}")

print("\nsorted() makes a new list; sort() changes the list and returns None:")
alphabetical = sorted(shopping)
print(f"  sorted(shopping) = {alphabetical}")
print(f"  shopping is unchanged: {shopping}")
result = shopping.sort()
print(f"  shopping.sort() returned {result!r}; now shopping = {shopping}")
shopping.sort(key=len)  # sort by a key: here, the length of each word
print(f"  shopping.sort(key=len): {shopping}")

prices = [18.99, 32.5, 89.0, 25.0]
print(f"\nprices {prices}: min {min(prices)}, max {max(prices)}, total {sum(prices):.2f}")

assert last == "milk" and result is None and alphabetical == sorted(alphabetical)
assert shopping == ["eggs", "rice", "apples", "coffee", "brown bread"]
