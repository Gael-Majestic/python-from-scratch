# Lecture 11 - the two most useful dictionary patterns: counting and grouping.
# Run:  python lectures/11-dictionaries/examples/counting_and_grouping.py

text = "the cat and the hat and the bat sat on the mat"

# Counting: key = word, value = how many times we have seen it
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1  # the count so far (0 the first time) plus one
print(f"word counts: {counts}")

most_common = None
for word, count in counts.items():  # best-so-far pattern (lecture 8)
    if most_common is None or count > counts[most_common]:
        most_common = word
print(f"most common word: {most_common!r} ({counts[most_common]} times)")

print("\nStep by step for the first five words:")
trace = {}
for word in text.split()[:5]:
    before = trace.get(word, 0)
    trace[word] = before + 1
    print(f"  {word!r:<6} seen {before} times before -> now {trace[word]}   {trace}")

# Grouping: key = course, value = list of students
enrolments = [
    ("Amara", "Python"),
    ("Ben", "Data"),
    ("Chen", "Python"),
    ("Dineo", "Networks"),
    ("Erik", "Data"),
]
by_course = {}
for student, course in enrolments:
    if course not in by_course:
        by_course[course] = []  # first student in this course: start an empty list
    by_course[course].append(student)
print("\nstudents by course:")
for course, students in by_course.items():
    print(f"  {course:<9} {', '.join(students)}")

# the same grouping with setdefault, in one line per item
by_letter = {}
for student, _ in enrolments:
    by_letter.setdefault(student[0], []).append(student)
print(f"\nby first letter (setdefault): {by_letter}")

assert counts["the"] == 4 and most_common == "the"
assert by_course == {"Python": ["Amara", "Chen"], "Data": ["Ben", "Erik"], "Networks": ["Dineo"]}
