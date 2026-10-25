# Lecture 20 - every value is an object, and every type is a class.
# Run:  python lectures/20-oop-classes-and-objects/examples/everything_is_an_object.py

print("The built-in types are classes:")
for value in ["hello", [67, 82], 42, 3.5, {"a": 1}]:
    print(f"  {value!r:<12} is an instance of the class {type(value).__name__!r}")

print("\nMethod calls you already know, written the long way:")
word = "hello"
print(f"  word.upper()     = {word.upper()!r}")
print(f"  str.upper(word)  = {str.upper(word)!r}     <- self is word")
marks = [67, 82]
list.append(marks, 91)  # the same as marks.append(91)
print(f"  list.append(marks, 91) -> marks = {marks}")


class Student:
    """A student with a name and a list of marks."""

    def __init__(self, name):
        self.name = name
        self.marks = []  # every student starts with their OWN empty list

    def add_mark(self, mark):
        self.marks.append(mark)

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)


print("\nA list of our own objects, handled in a loop like any other values:")
roster = [Student("Amara"), Student("Ben"), Student("Chen")]
marks_by_name = {"Amara": [72, 85], "Ben": [55, 61, 48], "Chen": [91]}
for student in roster:
    for mark in marks_by_name[student.name]:
        student.add_mark(mark)
for student in roster:
    print(f"  {student.name:<6} marks {student.marks!s:<14} average {student.average():.1f}")

best = max(roster, key=lambda s: s.average())  # key functions work on objects too (lecture 16)
print(f"\nbest average: {best.name}")
print(f"isinstance(best, Student): {isinstance(best, Student)}; type(best): {type(best).__name__}")

assert marks == [67, 82, 91] and best.name == "Chen" and roster[1].marks == [55, 61, 48]
assert roster[0].marks is not roster[1].marks  # separate lists, created in __init__
