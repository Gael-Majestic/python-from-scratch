# Lecture 10 - sets: removing duplicates and the set operations.
# Run:  python lectures/10-tuples-and-sets/examples/set_operations.py

visits = ["home", "about", "home", "shop", "home", "about", "contact"]
pages = set(visits)
print(f"pages visited: {visits}")
print(f"distinct pages: {sorted(pages)}  ({len(pages)} of {len(visits)} visits)")

python_students = {"Amara", "Ben", "Chen", "Dineo"}
data_students = {"Chen", "Dineo", "Erik"}
print(f"\nPython course: {sorted(python_students)}")
print(f"Data course:   {sorted(data_students)}")

operations = {
    "both courses        a & b": python_students & data_students,
    "either course       a | b": python_students | data_students,
    "only Python         a - b": python_students - data_students,
    "only Data           b - a": data_students - python_students,
    "exactly one course  a ^ b": python_students ^ data_students,
}
for label, result in operations.items():
    print(f"  {label}:  {sorted(result)}")

print("\nChanging a set:")
tags = {"python", "beginner"}
tags.add("tutorial")
tags.add("python")  # already there: nothing changes
tags.discard("advanced")  # not there: discard does not complain
print(f"  tags = {sorted(tags)}")
try:
    tags.remove("advanced")
except KeyError:
    print("  tags.remove('advanced') -> KeyError (use discard if it may be absent)")

print("\nSets have no order and no positions:")
try:
    tags[0]
except TypeError as error:
    print(f"  tags[0] -> TypeError: {error}")

print("\nOnly unchangeable values can go in a set:")
try:
    bad = {[1, 2]}  # a list inside a set
except TypeError as error:
    print(f"  {{[1, 2]}} -> TypeError: {error}")
good = {(1, 2)}  # a tuple cannot change, so it is allowed
print(f"  {{(1, 2)}} works: {good}")

assert python_students & data_students == {"Chen", "Dineo"}
assert python_students ^ data_students == {"Amara", "Ben", "Erik"}
assert set() != {} and type({}) is dict
