# Lecture 5 - type conversions: what works, what fails, and one surprise.
# Run:  python lectures/05-input-output-and-conversion/examples/conversions.py

conversions = [
    'int("42")',
    'int(" 42 ")',
    "int(3.9)",
    "round(3.9)",
    'int(float("3.5"))',
    'float("3.5")',
    'float("42")',
    "str(42)",
    "str(3.5)",
    'int("3.5")',
    'int("forty")',
    'int("")',
    'float("3,5")',
]

print(f"{'expression':<20}result")
results = {}
for expression in conversions:
    try:
        value = eval(expression)
        shown = f"{value!r}  ({type(value).__name__})"
    except ValueError as error:
        value = "ValueError"
        shown = f"ValueError: {error}"
    results[expression] = value
    print(f"{expression:<20}{shown}")

print("\nbool() of strings: only the EMPTY string is False")
for text in ["yes", "no", "False", "0", " ", ""]:
    print(f"  bool({text!r:<8}) = {bool(text)}")

print("\nReading a yes/no answer correctly: compare the text")
for typed in ["Yes", " y ", "no", "False"]:
    agreed = typed.strip().lower() in ("y", "yes")
    print(f"  user typed {typed!r:<8} -> agreed: {agreed}")

print("\nChecking before converting with isdigit():")
for typed in ["42", "4.2", "-4", "forty"]:
    print(f"  {typed!r:<8}.isdigit() = {typed.isdigit()}")

assert results['int("42")'] == 42 and results["int(3.9)"] == 3 and results["round(3.9)"] == 4
assert results['int("3.5")'] == "ValueError" and results['float("3,5")'] == "ValueError"
assert bool("False") is True and bool("") is False
