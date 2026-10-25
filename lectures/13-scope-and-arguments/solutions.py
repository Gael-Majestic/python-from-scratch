# Lecture 13 - solutions to the exercises.
# Run:  python lectures/13-scope-and-arguments/solutions.py

# Exercise 1 - predict
# show() assigns x = 20 inside its own room, so that x is LOCAL. It prints 20.
# The global x is never touched, so the last print shows 10.
x = 10


def show():
    x = 20
    print(f"  inside show: {x}")
    return x


print("Exercise 1")
inner = show()
print(f"  outside: {x}")
assert (inner, x) == (20, 10)


# Exercise 2 - defaults and keyword arguments
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print("\nExercise 2")
results = [greet("Thandi"), greet("Thandi", "Sawubona"), greet(greeting="Molo", name="Ben")]
for r in results:
    print(f"  {r}")
assert results == ["Hello, Thandi!", "Sawubona, Thandi!", "Molo, Ben!"]


# Exercise 3 - any number of arguments
def mean(*numbers):
    return sum(numbers) / len(numbers)


marks = [70, 85, 90]
print(f"\nExercise 3: mean(2, 4, 9) = {mean(2, 4, 9)}, mean(*marks) = {mean(*marks):.2f}")
assert mean(2, 4, 9) == 5 and round(mean(*marks), 2) == 81.67


# Exercise 4 - collecting keyword arguments
def build_profile(name, **info):
    profile = {"name": name}
    profile.update(info)  # add every extra keyword argument
    return profile


p = build_profile("Amara", city="Johannesburg", languages=["Python", "SQL"])
print(f"\nExercise 4: {p}")
assert p == {"name": "Amara", "city": "Johannesburg", "languages": ["Python", "SQL"]}


# Exercise 5 - the mutable default trap
def log_broken(message, history=[]):  # noqa: B006 - the bug
    history.append(message)
    return history


log_broken("first")
shared = log_broken("second")  # expected ['second'], got ['first', 'second']
print(f"\nExercise 5: broken version -> {shared}")


def log(message, history=None):
    if history is None:
        history = []
    history.append(message)
    return history


log("first")
fixed = log("second")
print(f"            fixed version  -> {fixed}")
assert shared == ["first", "second"] and fixed == ["second"]


# Exercise 6 - no side effects
def with_bonus(marks, bonus):
    new_marks = []
    for mark in marks:
        new_marks.append(mark + bonus)
    return new_marks


original = [45, 60, 72]
boosted = with_bonus(original, 5)
print(f"\nExercise 6: original {original} (unchanged), boosted {boosted}")
assert original == [45, 60, 72] and boosted == [50, 65, 77] and boosted is not original

print("\nAll lecture 13 solutions check out.")
