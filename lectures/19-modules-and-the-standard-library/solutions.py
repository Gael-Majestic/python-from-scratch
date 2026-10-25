# Lecture 19 - solutions to the exercises.
# Run:  python lectures/19-modules-and-the-standard-library/solutions.py

import math
import random
import statistics
from collections import Counter, defaultdict, namedtuple
from datetime import date

# Exercise 1 - top three words
paragraph = "it was the best of times it was the worst of times it was the age of wisdom"
top_three = Counter(paragraph.split()).most_common(3)
print(f"Exercise 1: {top_three}")
assert top_three[0] == ("it", 3) and len(top_three) == 3

# Exercise 2 - days until the end of the year
today = date(2026, 10, 25)  # a fixed "today" so the answer is the same on every run
end_of_year = date(2026, 12, 31)
days_left = (end_of_year - today).days
print(f"Exercise 2: {days_left} days left; 31 December 2026 is a {end_of_year:%A}")
assert days_left == 67 and end_of_year.strftime("%A") == "Thursday"

# Exercise 3 - 6,000 dice rolls
random.seed(1)
faces = Counter(random.randint(1, 6) for _ in range(6000))
print(f"Exercise 3: {dict(sorted(faces.items()))}  (each face close to 1,000)")
assert sum(faces.values()) == 6000 and all(900 < count < 1100 for count in faces.values())

# Exercise 4 - grouping with defaultdict
enrolments = [("Amara", "Python"), ("Ben", "Data"), ("Chen", "Python"), ("Dineo", "Networks")]
by_course = defaultdict(list)
for student, course in enrolments:
    by_course[course].append(student)
print(f"Exercise 4: {dict(by_course)}")
assert by_course["Python"] == ["Amara", "Chen"]

# Exercise 5 - namedtuple and math.dist
Point = namedtuple("Point", "x y")
a, b = Point(1, 2), Point(4, 6)
print(f"Exercise 5: distance from {a} to {b} = {math.dist(a, b)}")
assert math.dist(a, b) == 5.0

# Exercise 6 - statistics
marks = [67, 82, 45, 91, 58, 74]
summary = (round(statistics.mean(marks), 2), statistics.median(marks), round(statistics.stdev(marks), 2))
print(f"Exercise 6: mean {summary[0]}, median {summary[1]}, standard deviation {summary[2]}")
assert summary == (69.5, 70.5, 16.6)

print("\nAll lecture 19 solutions check out.")
