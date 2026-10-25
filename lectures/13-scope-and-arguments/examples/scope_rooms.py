# Lecture 13 - scope: each call has its own room.
# Run:  python lectures/13-scope-and-arguments/examples/scope_rooms.py

VAT_RATE = 0.15  # global: defined at the top level of the file


def add_tax(price):
    tax = price * VAT_RATE  # tax is local; VAT_RATE is read from the global room
    print(f"  inside add_tax: local names = {sorted(locals())}")
    return price + tax


total = add_tax(100)
print(f"total = {total}")
try:
    print(tax)  # noqa: F821 - tax only existed inside the call
except NameError as error:
    print(f"outside the function: NameError: {error}")

print("\nTwo functions, two variables called 'result', no interference:")


def area(w, h):
    result = w * h
    return result


def perimeter(w, h):
    result = 2 * (w + h)
    return result


print(f"  area(3, 4) = {area(3, 4)}, perimeter(3, 4) = {perimeter(3, 4)}")

print("\nThe UnboundLocalError puzzle:")
count = 0


def broken_increment():
    count = count + 1  # noqa: F823 - assigning makes count local for the WHOLE function
    return count


try:
    broken_increment()
except UnboundLocalError as error:
    print(f"  UnboundLocalError: {error}")

print("\nThe fix: pass the value in, return the result out")


def increment(value):
    return value + 1


count = increment(count)
count = increment(count)
print(f"  count = {count}")

assert total == 115.0 and count == 2 and area(3, 4) == 12 and perimeter(3, 4) == 14
