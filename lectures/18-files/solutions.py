# Lecture 18 - solutions to the exercises (all files live in a temporary folder).
# Run:  python lectures/18-files/solutions.py

import csv
import json
import tempfile
from pathlib import Path


# Exercise 1 - word count
def word_count(path):
    lines = words = chars = 0
    with open(path, encoding="utf-8") as file:
        for line in file:
            lines += 1
            words += len(line.split())
            chars += len(line)
    return lines, words, chars


# Exercise 2 - copy in uppercase
def shout_copy(source, destination):
    with open(source, encoding="utf-8") as src, open(destination, "w", encoding="utf-8") as dst:
        for line in src:
            dst.write(line.upper())


# Exercise 3 - top earner per department
def top_earners(path):
    best = {}  # department -> (salary, name)
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            salary = int(row["salary"])
            dept = row["department"]
            if dept not in best or salary > best[dept][0]:
                best[dept] = (salary, row["name"])
    return {dept: name for dept, (salary, name) in best.items()}


# Exercise 4 - settings with defaults
DEFAULTS = {"theme": "light", "font_size": 12, "language": "en"}


def load_settings(path):
    try:
        with open(path, encoding="utf-8") as file:
            saved = json.load(file)
    except FileNotFoundError:
        saved = {}
    settings = {**DEFAULTS, **saved}  # saved values win over the defaults
    with open(path, "w", encoding="utf-8") as file:
        json.dump(settings, file, indent=2)
    return settings


# Exercise 5 - log file
def log(message, path, timestamp):
    with open(path, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {message}\n")


# Exercise 6 - friendly message for a missing file
def first_line(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.readline().rstrip("\n")
    except FileNotFoundError:
        return f"Sorry, {Path(path).name} does not exist."


with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)

    poem = folder / "poem.txt"
    poem.write_text("Roses are red\nViolets are blue\n", encoding="utf-8")
    counts = word_count(poem)
    print(f"Exercise 1: lines, words, characters = {counts}")
    assert counts == (2, 6, 31)

    shout_copy(poem, folder / "loud.txt")
    loud = (folder / "loud.txt").read_text(encoding="utf-8")
    print(f"Exercise 2: {loud.splitlines()}")
    assert loud == "ROSES ARE RED\nVIOLETS ARE BLUE\n"

    staff = folder / "staff.csv"
    staff.write_text(
        "name,department,salary\nAmara,IT,52000\nBen,HR,41000\nChen,IT,61000\nDineo,HR,39000\n",
        encoding="utf-8",
    )
    top = top_earners(staff)
    print(f"Exercise 3: {top}")
    assert top == {"IT": "Chen", "HR": "Ben"}

    settings_file = folder / "settings.json"
    settings_file.write_text('{"theme": "dark"}', encoding="utf-8")
    settings = load_settings(settings_file)
    print(f"Exercise 4: {settings}")
    assert settings == {"theme": "dark", "font_size": 12, "language": "en"}
    assert json.loads(settings_file.read_text(encoding="utf-8")) == settings

    log_file = folder / "app.log"
    log("started", log_file, "2026-10-25 14:30")
    log("stopped", log_file, "2026-10-25 14:31")
    print(f"Exercise 5: {log_file.read_text(encoding='utf-8').splitlines()}")
    assert log_file.read_text(encoding="utf-8").count("\n") == 2

    print(f"Exercise 6: {first_line(poem)!r} / {first_line(folder / 'nope.txt')!r}")
    assert first_line(poem) == "Roses are red"

print("\nAll lecture 18 solutions check out.")
