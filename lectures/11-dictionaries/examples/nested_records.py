# Lecture 11 - nested data: a list of dictionaries (the shape of JSON).
# Run:  python lectures/11-dictionaries/examples/nested_records.py

students = [
    {"name": "Amara", "course": "Python", "marks": [72, 85, 90]},
    {"name": "Ben", "course": "Data", "marks": [55, 61, 48]},
    {"name": "Chen", "course": "Python", "marks": [91, 88, 95]},
]

print("Reading nested data one step at a time:")
print(f"  students[1]                 -> {students[1]}")
print(f"  students[1]['marks']        -> {students[1]['marks']}")
print(f"  students[1]['marks'][0]     -> {students[1]['marks'][0]}")

print("\nReport:")
print(f"  {'name':<7}{'course':<8}{'average':>8}  result")
course_totals = {}  # key: course, value: list of averages
for student in students:
    average = sum(student["marks"]) / len(student["marks"])
    student["average"] = round(average, 1)  # add a new key to each record
    result = "pass" if average >= 50 else "FAIL"
    print(f"  {student['name']:<7}{student['course']:<8}{average:>8.1f}  {result}")
    course_totals.setdefault(student["course"], []).append(average)

print("\nAverage per course:")
for course, averages in course_totals.items():
    print(f"  {course:<7} {sum(averages) / len(averages):.1f}")

print(f"\nThe first record now has an 'average' key too: {students[0]}")

assert students[2]["average"] == 91.3 and students[1]["marks"][0] == 55
assert list(course_totals) == ["Python", "Data"]
