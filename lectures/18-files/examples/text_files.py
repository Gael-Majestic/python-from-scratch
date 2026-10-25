# Lecture 18 - reading and writing text files, and pathlib.
# Everything happens in a temporary folder, deleted at the end.
# Run:  python lectures/18-files/examples/text_files.py

import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp) / "notes"
    folder.mkdir()
    path = folder / "diary.txt"  # the / operator joins path parts
    print(f"file name {path.name!r}, stem {path.stem!r}, suffix {path.suffix!r}")
    print(f"exists before writing: {path.exists()}")

    with open(path, "w", encoding="utf-8") as file:  # "w": create (or empty) the file
        file.write("Monday: learned about files\n")
        file.write("Tuesday: wrote my first CSV\n")
    print(f"exists after writing:  {path.exists()}")

    with open(path, "a", encoding="utf-8") as file:  # "a": add to the end
        file.write("Wednesday: JSON\n")

    print("\nReading line by line:")
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            print(f"  {number}: {line!r}  ->  {line.rstrip()}")

    text = path.read_text(encoding="utf-8")
    print(f"\nread_text(): {len(text.splitlines())} lines, {len(text.split())} words, {len(text)} characters")

    print("\nOpening an existing file with 'w' erases it first:")
    with open(path, "w", encoding="utf-8") as file:
        file.write("Oops\n")
    print(f"  the file now contains {path.read_text(encoding='utf-8')!r}")

    (folder / "todo.txt").write_text("buy milk\n", encoding="utf-8")
    (folder / "image.png").write_bytes(b"\x89PNG")
    print(f"\ntext files in the folder: {sorted(p.name for p in folder.glob('*.txt'))}")

    print("\nReading a file that does not exist:")
    try:
        open(folder / "missing.txt", encoding="utf-8")
    except FileNotFoundError as error:
        print(f"  FileNotFoundError: {error.strerror}")

    print("\nEncodings: the same text, different bytes")
    word = "Ga" + chr(235) + "l"  # chr(235) is the letter e with two dots (keeps this file plain ASCII)
    print(f"  {word!r} as UTF-8:  {word.encode('utf-8')}")
    print(f"  {word!r} as cp1252: {word.encode('cp1252')}  <- read as UTF-8 this would fail")

    assert path.read_text(encoding="utf-8") == "Oops\n"
    assert len(text.splitlines()) == 3
print("\n(the temporary folder has been deleted)")
