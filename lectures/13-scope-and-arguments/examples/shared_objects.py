# Lecture 13 - the mutable default trap, and mutating versus rebinding a parameter.
# Run:  python lectures/13-scope-and-arguments/examples/shared_objects.py


def add_item_broken(item, basket=[]):  # noqa: B006 - the bug we want to show
    basket.append(item)
    return basket


print("The trap: the default list is created ONCE, when def runs, and shared by every call")
first = add_item_broken("apple")
second = add_item_broken("pear")
print(f"  add_item_broken('apple') -> {first}")
print(f"  add_item_broken('pear')  -> {second}   <- the apple is still there")
print(f"  both calls returned the same list: {first is second}")


def add_item(item, basket=None):
    if basket is None:
        basket = []  # a fresh list on every call that did not pass one
    basket.append(item)
    return basket


print("\nThe fix: default None, create the list inside")
print(f"  add_item('apple') -> {add_item('apple')}")
print(f"  add_item('pear')  -> {add_item('pear')}")

print("\nA parameter is tied to the SAME object as the argument:")


def mutate(items):
    items.append(99)  # changes the shared list


def rebind(items):
    items = [1, 2, 3]  # noqa: F841 - re-ties only the LOCAL name


data = [5, 6]
mutate(data)
print(f"  after mutate(data): data = {data}   (the caller sees the change)")
rebind(data)
print(f"  after rebind(data): data = {data}   (unchanged: only the local name moved)")


def with_bonus(marks, bonus):
    """Return a NEW list; the caller's list is not touched."""
    return [mark + bonus for mark in marks]


original = [50, 60]
boosted = with_bonus(original, 5)
print(f"\nA function without side effects: original {original}, boosted {boosted}")

assert first is second and second == ["apple", "pear"]
assert add_item("pear") == ["pear"] and data == [5, 6, 99] and original == [50, 60]
