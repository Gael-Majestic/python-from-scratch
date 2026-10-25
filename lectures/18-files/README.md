# Lecture 18 · Files: text, CSV and JSON

## In this lecture you will learn

- what files and **paths** are, and how to work with them using `pathlib`;
- how to **read** and **write** text files, the modes `r`, `w`, `a`, and why `with` matters;
- why you should always give an **encoding**;
- how to read and write **CSV** files (spreadsheets) and **JSON** files (structured data);
- how to make a program **remember** things between runs.

## 1. Why files?

Everything a program stores in variables disappears when it ends. **Files** keep data on disk: a to-do
list that survives a restart, a report to send, a dataset to analyse, the settings of an app.

A file has a **path** that says where it is:

```text
 absolute path   C:\Users\Thandi\Documents\marks.csv      (from the top of the drive)
                 /home/thandi/documents/marks.csv          (Linux and macOS)
 relative path   data/marks.csv                            (from the CURRENT folder)
```

A relative path is resolved from the **current working directory**: the folder the terminal was in when
you ran `python`. "File not found" very often means "you ran the program from a different folder".

## 2. Paths with `pathlib`

The standard library's `pathlib` handles paths on every operating system:

```python
from pathlib import Path

folder = Path("data")
file = folder / "marks.csv"  # the / operator joins path parts: data/marks.csv (or data\marks.csv)
file.exists()  # True or False
file.name, file.stem, file.suffix  # 'marks.csv', 'marks', '.csv'
folder.mkdir(exist_ok=True)  # create the folder (no error if it already exists)
list(folder.glob("*.csv"))  # all CSV files in the folder
Path.cwd()  # the current working directory
```

## 3. Reading and writing text

The quickest way, for small files:

```python
path = Path("notes.txt")
path.write_text("first line\nsecond line\n", encoding="utf-8")
text = path.read_text(encoding="utf-8")
```

The general way is `open()`, inside a **`with`** block:

```python
with open("notes.txt", "w", encoding="utf-8") as file:  # "w": write (creates or EMPTIES the file)
    file.write("first line\n")
    file.write("second line\n")
# here the file is closed automatically, even if an error happened inside the block

with open("notes.txt", "a", encoding="utf-8") as file:  # "a": append to the end
    file.write("third line\n")

with open("notes.txt", encoding="utf-8") as file:  # "r" (the default): read
    for line in file:  # one line at a time, memory-friendly
        print(line.rstrip("\n"))  # each line ends with "\n"; strip it
```

| Mode | Meaning | If the file exists | If not |
|---|---|---|---|
| `"r"` | read (default) | read it | `FileNotFoundError` |
| `"w"` | write | **erased**, then written | created |
| `"a"` | append | write at the end | created |
| `"x"` | create | `FileExistsError` | created |

```text
 with open(...) as file:     ┌─ the file is opened
     ...work with file...    │
 (end of the block)          └─ the file is closed, ALWAYS: normally, on return, or on an exception
```

Why does closing matter? Written data may sit in a memory buffer until the file is closed, and an open file
can stay locked (on Windows, others cannot delete or rename it). `with` guarantees the close; it is the
`try`/`finally` of lecture 17 built in.

### Always give an encoding

A text file is stored as **bytes**; an **encoding** says how characters become bytes. `UTF-8` handles every
language and is the standard on the web, Linux and macOS. On Windows, Python's default encoding may be a
different, older one (often cp1252), so a file written on one computer can be unreadable on another, and
characters like "ë" or "€" break. **Write `encoding="utf-8"` every time** you open a text file.

## 4. CSV: tables in text

A **CSV** file ("comma-separated values") stores a table, one row per line. Spreadsheets open and save it.

```text
name,course,mark
Amara,Python,82
Ben,Data,67
```

Splitting lines on commas by hand breaks as soon as a value contains a comma (`"Nkosi, Thandi"`). Use the
`csv` module, which handles quoting correctly:

```python
import csv

with open("marks.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):  # each row is a dict keyed by the header line
        print(row["name"], int(row["mark"]))  # values are always STRINGS: convert them

with open("report.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "result"])
    writer.writerow(["Amara", "pass"])
```

(`newline=""` is what the `csv` documentation asks for, so that line endings are written correctly on
every system.)

## 5. JSON: structured data

**JSON** stores nested data (lecture 11's lists and dictionaries) as text. It is the format of web APIs and
many configuration files, and it maps directly onto Python types:

| JSON | Python |
|---|---|
| object `{"a": 1}` | `dict` |
| array `[1, 2]` | `list` |
| string `"text"` | `str` |
| number `42`, `3.5` | `int`, `float` |
| `true`, `false`, `null` | `True`, `False`, `None` |

```python
import json

contacts = [{"name": "Thandi", "phone": "082 555 0101", "tags": ["family"]}]
with open("contacts.json", "w", encoding="utf-8") as file:
    json.dump(contacts, file, indent=2)  # indent=2 makes it readable for humans

with open("contacts.json", encoding="utf-8") as file:
    loaded = json.load(file)  # back to lists and dicts
```

`json.dumps(data)` and `json.loads(text)` do the same with strings instead of files.

## 6. Making a program remember

The pattern for any program that keeps data between runs:

```text
 start:  load the data from the file (or start empty if the file does not exist yet)
 run:    work with normal Python lists and dicts
 end:    save the data back to the file
```

```python
def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []  # first run: no file yet, start with an empty list
```

## Examples

All examples work in a temporary folder, so running them leaves nothing behind.

- [`examples/text_files.py`](examples/text_files.py): write, append, read line by line, `pathlib`
  operations, and what `"w"` does to an existing file.
- [`examples/csv_report.py`](examples/csv_report.py): read marks from a CSV file (including a name with a
  comma), compute averages, and write a report CSV.
- [`examples/json_contacts.py`](examples/json_contacts.py): a contact book that loads, changes and saves
  itself in JSON, starting empty on the first run.

## How to think about it

- **Files are just the start and the end.** Read the data into normal structures, do all the work there,
  write the result. Do not mix file handling into every function.
- **Everything read from a text file is text.** Convert numbers, as you did with `input()` in lecture 5.
- **Think about the first run** (the file does not exist yet) and about bad files (empty, wrong format).

## Common mistakes

- Opening with `"w"` when you meant `"a"`: the old content is gone.
- Forgetting `encoding="utf-8"`: works on your machine, breaks on someone else's.
- Not closing files (use `with`).
- Running the program from another folder, so relative paths point to the wrong place.
- Treating CSV values as numbers without converting them (`"82" > "9"` is `False`: text compares letter by
  letter).

## Exercises

1. **Word count.** Write a function returning the number of lines, words and characters in a text file.
2. **Shout.** Copy a text file to a new file with every line in uppercase.
3. **Top earner per department.** From a CSV with `name,department,salary`, find the highest-paid person
   in each department.
4. **Settings.** Load `settings.json` if it exists, fill in missing keys from a dict of defaults, and save
   the result.
5. **Log file.** Write `log(message, path)` that appends a line `"[2026-10-25 14:30] message"` to a log
   file (pass the timestamp in as a string so that it can be tested).
6. **Missing file.** Make a function that prints the first line of a file, or a friendly message if the file
   does not exist.

Solutions: [`solutions.py`](solutions.py)

## Summary

- Paths are absolute or relative to the current working directory; use `pathlib.Path` and `/`.
- Open files in a `with` block; modes `r`, `w` (erases!), `a`, `x`; always `encoding="utf-8"`.
- `csv.DictReader` / `csv.writer` for tables; `json.load` / `json.dump` for nested data.
- Everything read is text; convert numbers.
- Persistent programs: load at start (empty on first run), work in memory, save at the end.

## Official documentation

- [The Python Tutorial, 7.2. Reading and writing files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [`pathlib`: object-oriented filesystem paths](https://docs.python.org/3/library/pathlib.html)
- [`csv`: CSV file reading and writing](https://docs.python.org/3/library/csv.html)
- [`json`: JSON encoder and decoder](https://docs.python.org/3/library/json.html)
- [Built-in functions: `open`](https://docs.python.org/3/library/functions.html#open)

[Course index](../../README.md) · Previous: [Lecture 17](../17-errors-and-exceptions/README.md) ·
Next: [Lecture 19 · Modules, packages and the standard library](../19-modules-and-the-standard-library/README.md)
