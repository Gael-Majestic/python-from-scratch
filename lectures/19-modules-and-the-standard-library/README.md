# Lecture 19 · Modules, packages and the standard library

## In this lecture you will learn

- what a **module** is, the forms of `import`, and how Python finds modules;
- how to split your own program into modules and **packages**;
- what `if __name__ == "__main__":` means, and why you see it everywhere;
- **virtual environments** and `pip`, to install other people's packages safely;
- a tour of the **standard library** modules you will use most.

## 1. Modules

A **module** is simply a `.py` file. Its functions, classes and variables can be used from other files by
**importing** it. Python comes with hundreds of modules (the **standard library**), and hundreds of
thousands more can be installed from the Python Package Index (PyPI).

```python
import math  # the whole module; use its contents with the module name

math.sqrt(16)  # 4.0

from math import sqrt, pi  # bring specific names in directly

sqrt(16)

import statistics as stats  # a shorter name for the module

stats.mean([1, 2, 3])

from math import *  # everything: avoid, you cannot tell where names come from
```

`import math` keeps the origin visible (`math.sqrt` tells the reader where `sqrt` comes from), which is
why it is often preferred. A module's code runs **once**, the first time it is imported; later imports
reuse it.

## 2. Where Python looks

When you write `import shop`, Python searches a list of folders (`sys.path`) in order and uses the **first**
`shop.py` (or `shop/` package) it finds:

```text
 sys.path, in order:
   1. the folder of the script you ran        ← your own files are found first!
   2. folders in the PYTHONPATH variable
   3. the standard library
   4. site-packages (packages installed with pip)
```

Because your own folder comes first, a file of yours with the same name as a standard module **hides** the
real one. Name your exercise `random.py` and `import random` imports *your* file, so `random.randint`
mysteriously "does not exist". Never name your files after modules you use (`random.py`, `math.py`,
`json.py`, `turtle.py`, `test.py`...).

## 3. Your own modules and packages

As programs grow, split them by topic. With two files in the same folder:

```python
# pricing.py
VAT_RATE = 0.15


def with_vat(price):
    return round(price * (1 + VAT_RATE), 2)
```

```python
# shop.py
import pricing

print(pricing.with_vat(100))  # 115.0
```

A **package** is a folder of modules, with an `__init__.py` file (it may be empty) that marks it as a
package:

```text
 myshop/
   __init__.py
   pricing.py
   inventory.py
 main.py              → from myshop import pricing      or   from myshop.pricing import with_vat
```

## 4. `if __name__ == "__main__":`

Every module has a variable `__name__`. When you **run** a file directly (`python pricing.py`), Python sets
its `__name__` to `"__main__"`. When the file is **imported**, `__name__` is the module's name
(`"pricing"`).

```text
 python pricing.py            import pricing  (from shop.py)
   __name__ == "__main__"       __name__ == "pricing"
   → the guarded block RUNS      → the guarded block is SKIPPED
```

So code under the guard runs only when the file is the program itself, not when it is imported as a
library:

```python
def with_vat(price):
    return round(price * 1.15, 2)


if __name__ == "__main__":
    # a quick demo or self-test: runs for "python pricing.py", not for "import pricing"
    print(with_vat(100))
```

Without the guard, importing `pricing` would print `115.0` as a side effect, every time.

## 5. Installing packages: virtual environments and pip

`pip` installs packages from PyPI: `pip install requests`. Installing everything into your main Python
leads to conflicts (project A needs version 1 of a package, project B version 2). A **virtual environment**
is a private, per-project folder of installed packages:

```bash
python -m venv .venv                 # create it once, inside the project folder
.venv\Scripts\activate               # Windows: activate it (the prompt shows (.venv))
source .venv/bin/activate            # Linux / macOS
pip install requests                 # installs into .venv only
pip freeze > requirements.txt        # record exact versions
pip install -r requirements.txt      # recreate the environment elsewhere
deactivate
```

Use one virtual environment per project, and add `.venv/` to `.gitignore` (the Git course explains why).

## 6. A tour of the standard library

"Batteries included": before writing something yourself, check whether the standard library already has
it.

| Module | Use it for | Example |
|---|---|---|
| `math` | square roots, rounding, trigonometry, `pi` | `math.sqrt(2)`, `math.ceil(4.1)`, `math.dist(p, q)` |
| `random` | random numbers and choices (games, simulations) | `random.randint(1, 6)`, `random.choice(items)`, `random.shuffle(cards)` |
| `statistics` | mean, median, standard deviation | `statistics.median(marks)` |
| `datetime` | dates, times, durations | `date(2026, 12, 31) - date.today()` |
| `collections` | `Counter`, `defaultdict`, `namedtuple`, `deque` | `Counter(words).most_common(3)` |
| `itertools` | combinations, permutations, chaining | `itertools.combinations(players, 2)` |
| `pathlib`, `os` | files and folders (lecture 18) | `Path("data").glob("*.csv")` |
| `json`, `csv` | data files (lecture 18) | `json.load(file)` |
| `time` | measuring durations, pausing | `time.perf_counter()`, `time.sleep(1)` |
| `decimal`, `fractions` | exact decimal money, exact fractions | `Decimal("0.1") + Decimal("0.2") == Decimal("0.3")` |

**Reproducible randomness:** `random.seed(42)` makes the sequence of "random" numbers the same on every
run, which is essential for testing and for repeatable simulations.

**`collections` highlights**, which replace patterns from lecture 11:

```python
from collections import Counter, defaultdict, namedtuple

Counter("the cat and the hat".split()).most_common(1)  # [('the', 2)]  counting in one line

groups = defaultdict(list)  # missing keys start as an empty list
groups["Python"].append("Amara")  # no "if key not in d" needed

Point = namedtuple("Point", ["x", "y"])  # a tuple with named fields
p = Point(3, 4)
p.x, p.y  # 3, 4
```

## Examples

- [`examples/stdlib_tour.py`](examples/stdlib_tour.py): `math`, seeded `random`, `statistics`, `datetime`,
  `collections`, `itertools` and `decimal`, each in a few lines.
- [`examples/own_package.py`](examples/own_package.py): creates a small package in a temporary folder,
  imports it, and runs a module both directly and by import to show `__name__`.
- [`examples/name_shadowing.py`](examples/name_shadowing.py): what happens when your own file is called
  `random.py` (in a separate process, so nothing else is affected).

## How to think about it

- **Search before you write**: "python standard library date difference" usually finds the module in
  seconds. Reading the official documentation of a module is a skill worth practising.
- **One module, one topic.** If a file grows past a few hundred lines, find a natural split.
- **Imports at the top** of the file, standard library first, then installed packages, then your own
  modules (PEP 8).

## Common mistakes

- Naming your file like a module you import (`random.py`).
- Code that runs on import because it is not under `if __name__ == "__main__":`.
- `pip install` into the wrong Python (use `python -m pip install ...` to be sure which Python gets it).
- `from module import *`, then not knowing where a name came from, or overwriting your own names.

## Exercises

1. **Top words.** With `collections.Counter`, print the three most common words of a paragraph.
2. **Days until.** With `datetime.date`, compute how many days are left from 25 October 2026 to
   31 December 2026, and which weekday 31 December 2026 is.
3. **Dice.** Simulate 6,000 rolls of a die with `random.seed(1)`; count each face with `Counter`.
4. **Grouping.** Rewrite the "students by course" grouping of lecture 11 with `defaultdict(list)`.
5. **Points.** Define `Point = namedtuple("Point", "x y")` and compute the distance between two points with
   `math.dist`.
6. **Statistics.** For `[67, 82, 45, 91, 58, 74]`, print the mean, median and standard deviation (2
   decimals).

Solutions: [`solutions.py`](solutions.py)

## Summary

- A module is a `.py` file; `import module`, `from module import name`, `import module as alias`.
- Python searches `sys.path`, your own folder first: never shadow standard module names.
- Packages are folders of modules with `__init__.py`.
- `if __name__ == "__main__":` runs code only when the file is executed, not imported.
- Use a virtual environment per project; `pip install`, `requirements.txt`.
- Learn the standard library: `math`, `random`, `statistics`, `datetime`, `collections`, `itertools`,
  `pathlib`, `json`, `csv`.

## Official documentation

- [The Python Tutorial, 6. Modules](https://docs.python.org/3/tutorial/modules.html)
- [The Python Tutorial, 12. Virtual environments and packages](https://docs.python.org/3/tutorial/venv.html)
- [The Python Tutorial, 10. Brief tour of the standard library](https://docs.python.org/3/tutorial/stdlib.html)
- [`__main__`: top-level code environment](https://docs.python.org/3/library/__main__.html)
- [`collections`](https://docs.python.org/3/library/collections.html),
  [`datetime`](https://docs.python.org/3/library/datetime.html),
  [`random`](https://docs.python.org/3/library/random.html),
  [`statistics`](https://docs.python.org/3/library/statistics.html)

[Course index](../../README.md) · Previous: [Lecture 18](../18-files/README.md) ·
Next: [Lecture 20 · Object-oriented programming 1: classes and objects](../20-oop-classes-and-objects/README.md)
