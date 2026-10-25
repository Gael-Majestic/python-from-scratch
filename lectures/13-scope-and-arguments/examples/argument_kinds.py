# Lecture 13 - every kind of argument.
# Run:  python lectures/13-scope-and-arguments/examples/argument_kinds.py


def make_order(item, quantity=1, *, gift_wrap=False):
    """item: positional or keyword; quantity: has a default; gift_wrap: keyword-only (after *)."""
    wrap = " (gift wrapped)" if gift_wrap else ""
    return f"{quantity} x {item}{wrap}"


calls = {
    'make_order("book", 2)': make_order("book", 2),
    'make_order("book")': make_order("book"),
    'make_order(quantity=3, item="pen")': make_order(quantity=3, item="pen"),
    'make_order("mug", gift_wrap=True)': make_order("mug", gift_wrap=True),
}
for text, result in calls.items():
    print(f"{text:<36} -> {result!r}")

try:
    make_order("mug", 1, True)  # gift_wrap can only be given by name
except TypeError as error:
    label = 'make_order("mug", 1, True)'
    print(f"{label:<36} -> TypeError: {error}")


def average(*numbers):
    """*numbers collects any number of positional arguments into a tuple."""
    print(f"  numbers = {numbers!r}")
    return sum(numbers) / len(numbers)


print("\n*args:")
print(f"  average(4, 8, 6) = {average(4, 8, 6)}")
marks = [70, 80, 90, 100]
print(f"  average(*marks)  = {average(*marks)}   (* unpacks the list into separate arguments)")


def profile(name, **details):
    """**details collects extra keyword arguments into a dict."""
    return {"name": name, **details}


print("\n**kwargs:")
print(f"  {profile('Thandi', city='Cape Town', course='CS')}")
settings = {"city": "Durban", "year": 2}
print(f"  {profile('Ben', **settings)}   (** unpacks the dict into keyword arguments)")

assert calls['make_order(quantity=3, item="pen")'] == "3 x pen"
assert average(4, 8, 6) == 6 and profile("Ben", **settings) == {"name": "Ben", "city": "Durban", "year": 2}
