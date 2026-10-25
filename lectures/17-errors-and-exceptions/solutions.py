# Lecture 17 - solutions to the exercises.
# Run:  python lectures/17-errors-and-exceptions/solutions.py


# Exercise 1 - safe division
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


print(f"Exercise 1: safe_divide(10, 4) = {safe_divide(10, 4)}, safe_divide(1, 0) = {safe_divide(1, 0)}")
assert safe_divide(10, 4) == 2.5 and safe_divide(1, 0) is None

# Exercise 2 - parse ages, counting rejects
raw = ["21", "abc", "35", "", "-4", "40"]
ages = []
rejected = 0
for text in raw:
    try:
        age = int(text)
    except ValueError:
        rejected += 1
        continue
    if 0 <= age <= 130:
        ages.append(age)
    else:
        rejected += 1
print(f"Exercise 2: ages {ages}, rejected {rejected}")
assert ages == [21, 35, 40] and rejected == 3


# Exercise 3 - one except for two exception types
def get_item(collection, key):
    try:
        return collection[key]
    except (IndexError, KeyError):  # a tuple of exception types
        return "missing"


print(f"Exercise 3: {get_item([1, 2], 5)!r}, {get_item({'a': 1}, 'b')!r}, {get_item({'a': 1}, 'a')!r}")
assert get_item([1, 2], 5) == "missing" and get_item({"a": 1}, "a") == 1


# Exercise 4 - validate and raise
def validate_mark(mark):
    if not isinstance(mark, (int, float)) or isinstance(mark, bool):
        raise ValueError(f"mark must be a number, got {mark!r}")
    if not 0 <= mark <= 100:
        raise ValueError(f"mark must be between 0 and 100, got {mark}")
    return mark


print("Exercise 4")
for value in [75, 101, "high"]:
    try:
        print(f"  validate_mark({value!r}) = {validate_mark(value)}")
    except ValueError as error:
        print(f"  validate_mark({value!r}) -> ValueError: {error}")


# Exercise 5 - a custom exception
class SensorError(Exception):
    """Raised when a sensor reading is physically implausible."""


def read_temperature(raw):
    value = float(raw)
    if not -50 <= value <= 60:
        raise SensorError(f"implausible temperature {value} C")
    return value


print("Exercise 5")
readings = []
for raw in ["21.5", "999", "-12"]:
    try:
        readings.append(read_temperature(raw))
    except SensorError as error:
        print(f"  warning: {error}, reading ignored")
print(f"  valid readings: {readings}")
assert readings == [21.5, -12.0]

# Exercise 6 - finally always runs
log = []


def returns_early():
    try:
        return "returned"
    finally:
        log.append("finally after return")


def raises():
    try:
        raise RuntimeError("boom")
    finally:
        log.append("finally after raise")


returns_early()
try:
    raises()
except RuntimeError:
    pass
print(f"Exercise 6: {log}")
assert log == ["finally after return", "finally after raise"]

print("\nAll lecture 17 solutions check out.")
