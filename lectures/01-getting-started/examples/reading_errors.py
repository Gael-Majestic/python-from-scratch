# Lecture 1 - reading error messages.
#
# Each small program below has one mistake. We ask Python to run it, catch the error it produces,
# and print the error next to the corrected code. (Catching errors with try/except is lecture 17;
# here it just lets one example show several errors without stopping.)
#
# Run:  python lectures/01-getting-started/examples/reading_errors.py

BROKEN_PROGRAMS = [
    # (broken code, fixed code)
    ('print("Hello"', 'print("Hello")'),
    ('Print("Hello")', 'print("Hello")'),
    ("print(Hello)", 'print("Hello")'),
    ('print("Age: " + 25)', 'print("Age:", 25)'),
    ('print("Total:" 10)', 'print("Total:", 10)'),
]

errors_seen = []
for broken, fixed in BROKEN_PROGRAMS:
    try:
        exec(compile(broken, "demo.py", "exec"))  # run the broken code
        error_text = "no error?"
    except Exception as error:  # noqa: BLE001 - we want to show any error
        error_text = f"{type(error).__name__}: {error}"
    errors_seen.append(error_text.split(":")[0])
    print(f"broken code:   {broken}")
    print(f"error:         {error_text}")
    print(f"fix:           {fixed}")
    print()

# Each fixed version runs without an error:
print("Running the fixed versions:")
for _, fixed in BROKEN_PROGRAMS:
    exec(fixed)

assert errors_seen == ["SyntaxError", "NameError", "NameError", "TypeError", "SyntaxError"]
