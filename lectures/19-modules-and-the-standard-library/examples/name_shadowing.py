# Lecture 19 - a file of yours called random.py hides the real random module.
#
# We create a folder with two files: random.py (a beginner's exercise) and game.py, which does
# "import random". Python looks in the script's own folder FIRST, so game.py gets the wrong module.
# Everything runs in a separate Python process, so this example cannot affect anything else.
#
# Run:  python lectures/19-modules-and-the-standard-library/examples/name_shadowing.py

import subprocess
import sys
import tempfile
from pathlib import Path

GAME = """import random
print("random was loaded from:", random.__file__)
print("dice roll:", random.randint(1, 6))
"""

with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    (folder / "game.py").write_text(GAME, encoding="utf-8")
    (folder / "random.py").write_text("print('my exercise about random numbers')\n", encoding="utf-8")

    print("Folder contents: game.py, random.py  (the exercise was saved as random.py)")
    result = subprocess.run([sys.executable, "game.py"], cwd=folder, capture_output=True, text=True)
    print("\npython game.py  ->")
    print("  " + (result.stdout + result.stderr).strip().replace("\n", "\n  "))
    shadowed = "has no attribute 'randint'" in result.stderr

    (folder / "random.py").rename(folder / "random_exercise.py")
    print("\nAfter renaming random.py to random_exercise.py:")
    result = subprocess.run([sys.executable, "game.py"], cwd=folder, capture_output=True, text=True)
    print("  " + result.stdout.strip().replace("\n", "\n  "))

print("\nNever name your files after modules you import: random.py, math.py, json.py, turtle.py ...")
assert shadowed and "dice roll" in result.stdout
