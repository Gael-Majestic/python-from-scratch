# Lecture 5 - input() always returns text.
#
# In a real program the next line would be:   age_text = input("Age: ")
# Here we write down what the user typed, so the example runs without a keyboard.
#
# Run:  python lectures/05-input-output-and-conversion/examples/input_is_text.py

age_text = "20"  # = input("Age: ")   the user typed 2, 0 and Enter

print(f"input() gave us {age_text!r}, of type {type(age_text).__name__}")

print("\nCalculating with the text directly goes wrong:")
try:
    age_text + 1
except TypeError as error:
    print(f"  age_text + 1  ->  TypeError: {error}")
print(f"  age_text * 3  ->  {age_text * 3!r}   (repeats the text, no error, wrong answer!)")

print("\nConvert first, then calculate:")
age = int(age_text)
print(f"  int(age_text) = {age!r}, of type {type(age).__name__}")
print(f"  next year you will be {age + 1}")

print("\nSeveral values on one line:")
line = "12 7"  # = input("Enter width and height: ")
width_text, height_text = line.split()
width, height = int(width_text), int(height_text)
print(f"  {line!r} -> split -> {line.split()} -> ints {width}, {height} -> area {width * height}")

assert age_text * 3 == "202020" and age + 1 == 21 and width * height == 84
