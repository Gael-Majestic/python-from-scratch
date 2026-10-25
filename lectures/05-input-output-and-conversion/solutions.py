# Lecture 5 - solutions to the exercises.
# The answers a user would type are written in the code; the real input() call is in a comment.
# Run:  python lectures/05-input-output-and-conversion/solutions.py

# Exercise 1 - next year
name = "Thandi"  # = input("Name: ")
age = int("20")  # = int(input("Age: "))
message = f"{name}, next year you will be {age + 1}."
print(f"Exercise 1: {message}")
assert message == "Thandi, next year you will be 21."

# Exercise 2 - BMI
weight = float("68")  # = float(input("Weight (kg): "))
height = float("1.75")  # = float(input("Height (m): "))
bmi = weight / height**2
print(f"Exercise 2: BMI = {bmi:.1f}")
assert f"{bmi:.1f}" == "22.2"

# Exercise 3 - int("12.5")
# int() only accepts text that looks like a whole number; "12.5" has a decimal point.
text = "12.5"
truncated = int(float(text))  # 12: float first, then cut off the decimals
rounded = round(float(text))  # 12: round() uses "round half to even" for .5, so 12.5 -> 12
whole_part = int(text.split(".")[0])  # 12: keep the text before the point
print(f"Exercise 3: {truncated}, {rounded}, {whole_part}  (and round(13.5) is {round(13.5)})")
assert truncated == rounded == whole_part == 12

# Exercise 4 - three numbers on one line
line = "12 7 30"  # = input("Three numbers: ")
a_text, b_text, c_text = line.split()
a, b, c = int(a_text), int(b_text), int(c_text)
total = a + b + c
average = total / 3
print(f"Exercise 4: sum {total}, average {average:.2f}")
assert total == 49 and f"{average:.2f}" == "16.33"

# Exercise 5 - bool() predictions
predictions = {"0": False, "-1": True, '"0"': True, '""': False, '" "': True, '"False"': True, "None": False}
print("Exercise 5")
for expression, expected in predictions.items():
    actual = bool(eval(expression))
    print(f"  bool({expression:<7}) = {actual}")
    assert actual is expected

print("\nAll lecture 5 solutions check out.")
