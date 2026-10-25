# Lecture 25 - a session with the final project, the command-line to-do app (project/todo.py).
#
# Each command is run as a real program in a separate process, exactly as you would type it in a
# terminal. The list is stored in a temporary folder, so nothing is left behind.
#
# Run:  python lectures/25-testing-and-final-project/examples/todo_demo.py

import subprocess
import sys
import tempfile
from pathlib import Path

TODO = Path(__file__).resolve().parent.parent / "project" / "todo.py"

with tempfile.TemporaryDirectory() as tmp:
    store = Path(tmp) / "todo.json"
    session = [
        ["add", "Finish the Python course", "--priority", "high"],
        ["add", "Read about Git"],
        ["add", "Tidy the desk", "--priority", "low"],
        ["done", "2"],
        ["list"],
        ["remove", "9"],  # an error, handled by the program
        ["clear-done"],
        ["list"],
    ]
    exit_codes = []
    for command in session:
        shown = " ".join(f'"{part}"' if " " in part else part for part in command)
        print(f"$ python todo.py {shown}")
        result = subprocess.run(
            [sys.executable, str(TODO), "--file", str(store), *command], capture_output=True, text=True
        )
        exit_codes.append(result.returncode)
        output = (result.stdout + result.stderr).rstrip()
        print("  " + output.replace("\n", "\n  "))
        if result.returncode:
            print(f"  (exit status {result.returncode})")

    print("\nThe saved file (JSON):")
    print(store.read_text(encoding="utf-8"))

assert exit_codes == [0, 0, 0, 0, 0, 1, 0, 0]
