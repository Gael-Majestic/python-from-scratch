# Python from Scratch

[![CI](https://github.com/Gael-Majestic/python-from-scratch/actions/workflows/ci.yml/badge.svg)](https://github.com/Gael-Majestic/python-from-scratch/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13%20%7C%203.14-blue)

A complete Python course for absolute beginners, in 25 lectures. It starts with what a program is
and ends with object-oriented design, testing and a finished application. The aim is not only to
learn the syntax but to understand **how logic works in code**: what the computer does with each
line, how to plan a program before writing it, and how to find out why it does not do what you
expected.

Every lecture contains:

- explanations with **illustrations** of what happens inside the computer (memory diagrams, trace
  tables, flowcharts, class diagrams);
- **runnable examples** that print what they demonstrate and check their own results;
- **"how to think about it"** advice, and the **common mistakes** beginners make;
- **exercises**, with worked **solutions** in `solutions.py`.

All examples and solutions are run automatically on Python 3.11 to 3.14 every time the course changes,
so the code you read is code that works.

## Syllabus

| # | Lecture | Key ideas |
|---|---|---|
| 1 | [Getting started: what a program is](lectures/01-getting-started/README.md) | instructions in order, the REPL and scripts, `print`, comments, reading error messages |
| 2 | [Values, types and variables](lectures/02-values-types-and-variables/README.md) | `int`, `float`, `str`, `bool`, `None`; variables as names tied to values; `x = x + 1`; trace tables |
| 3 | [Operators and expressions](lectures/03-operators-and-expressions/README.md) | arithmetic, `//` and `%` in practice, precedence, comparisons, `and`/`or`/`not`, short-circuiting, truthiness |
| 4 | [Strings](lectures/04-strings/README.md) | indexing and slicing with a ruler, immutability, string methods, `split`/`join`, f-string formatting |
| 5 | [Input, output and type conversion](lectures/05-input-output-and-conversion/README.md) | input-processing-output, `input()` returns text, `int`/`float`/`str`/`bool`, planning a small program |
| 6 | [Making decisions](lectures/06-making-decisions/README.md) | `if`/`elif`/`else`, indentation as structure, branch order, decision tables, `match`, conditional expressions |
| 7 | [`while` loops](lectures/07-while-loops/README.md) | loop anatomy, trace tables, counter/accumulator/sentinel/validation patterns, `break`/`continue`, infinite loops |
| 8 | [`for` loops and `range`](lectures/08-for-loops-and-range/README.md) | iterating over sequences, `range`, `for` vs `while`, total/count/best/search patterns, `enumerate`, `zip`, nested loops |
| 9 | [Lists](lectures/09-lists/README.md) | indexing and changing lists, methods, `sort` vs `sorted`, aliasing (two names, one list), copies, grids |
| 10 | [Tuples and sets](lectures/10-tuples-and-sets/README.md) | immutable records, packing and unpacking, unique items, fast membership (hashing), set operations, choosing a collection |
| 11 | [Dictionaries](lectures/11-dictionaries/README.md) | key-value lookup, `get` and `KeyError`, looping over items, counting and grouping patterns, nested data (JSON shape) |
| 12 | [Functions](lectures/12-functions/README.md) | `def` and calls, parameters vs arguments, `return` vs `print`, `None`, the call sequence, decomposition, docstrings |
| 13 | [Scope and arguments in depth](lectures/13-scope-and-arguments/README.md) | local and global names, LEGB, the call stack, keyword/default/`*args`/`**kwargs`, the mutable default trap |
| 14 | [Problem solving and algorithms](lectures/14-problem-solving-and-algorithms/README.md) | understand-plan-code-test-review, pseudocode, edge cases, debugging, linear and binary search, selection sort, counting steps (Big-O) |
| 15 | [Recursion](lectures/15-recursion/README.md) | base and recursive cases, the call stack going down and up, the leap of faith, memoisation, nested structures |
| 16 | [Comprehensions and functional tools](lectures/16-comprehensions-and-functional-tools/README.md) | list/dict/set comprehensions mapped to loops, generator expressions, functions as values, `lambda`, sorting with `key`, `any`/`all` |
| 17 | [Errors and exceptions](lectures/17-errors-and-exceptions/README.md) | reading multi-level tracebacks, `try`/`except`/`else`/`finally`, validation loops, raising and custom exceptions, not hiding bugs |
| 18 | [Files: text, CSV and JSON](lectures/18-files/README.md) | paths and `pathlib`, `with open`, modes, encodings, `csv`, `json`, programs that remember |
| 19 | [Modules, packages and the standard library](lectures/19-modules-and-the-standard-library/README.md) | `import` forms, `sys.path` and shadowing, your own modules and packages, `__name__ == "__main__"`, venv and pip, a standard library tour |
| 20 | [OOP 1: classes and objects](lectures/20-oop-classes-and-objects/README.md) | the problem objects solve, class as blueprint, `__init__`, attributes and methods, what `self` is (with memory diagrams), nouns and verbs to classes |
| 21 | [OOP 2: encapsulation, properties and special methods](lectures/21-oop-encapsulation-and-special-methods/README.md) | public interface vs internals, `@property`, invariants, class vs instance attributes, `__str__`/`__eq__`/`__add__`/`__lt__`/`__len__`, `@classmethod`, dataclasses |
| 22 | [OOP 3: inheritance and polymorphism](lectures/22-oop-inheritance-and-polymorphism/README.md) | is-a hierarchies, `super()`, overriding and extending, method lookup order, polymorphism, abstract base classes, duck typing, when not to inherit |
| 23 | [OOP 4: composition and design](lectures/23-oop-composition-and-design/README.md) | has-a and delegation, composition over inheritance, design principles, a system designed from requirements to class and sequence diagrams to code |
| 24 | [Iterators, generators and decorators](lectures/24-iterators-generators-and-decorators/README.md) | the iteration protocol, iterable classes, `yield` and lazy pipelines, closures, decorators, context managers |
| 25 | [Testing, good code, and the final project](lectures/25-testing-and-final-project/README.md) | `assert` and pytest, edge cases, TDD, type hints and style; a command-line to-do app with 18 tests |

## How to use this course

1. Install Python 3.11 or newer from [python.org](https://www.python.org/downloads/) (on Windows, tick
   *Add python.exe to PATH*). Check with `python --version`.
2. Get the course: `git clone https://github.com/Gael-Majestic/python-from-scratch.git`, or download
   the ZIP from GitHub.
3. Follow the lectures in order. For each one: read the text, **type** the small snippets yourself
   (do not copy and paste: typing is how your fingers and eyes learn), run the examples, then do the
   exercises before looking at the solutions.

```bash
cd python-from-scratch
python lectures/01-getting-started/examples/hello.py      # run one example
python lectures/01-getting-started/solutions.py           # check the solutions
```

An editor helps: [Visual Studio Code](https://code.visualstudio.com/) with the Python extension, or
[Thonny](https://thonny.org/), which is made for beginners and shows variables changing step by step.

To run all the checks yourself: `pip install -r requirements-dev.txt` then `pytest`.

## How the course is organised

```text
lectures/
  01-getting-started/
    README.md        the lecture: read this first
    examples/        programs that demonstrate the lecture (run them, change them)
    solutions.py     solutions to the exercises, with checks
  02-.../
tests/               runs every example and solution
```

## Official documentation

The course follows the official Python documentation and refers to it in every lecture:

- [The Python Tutorial](https://docs.python.org/3/tutorial/index.html)
- [The Python Standard Library](https://docs.python.org/3/library/index.html)
- [The Python Language Reference](https://docs.python.org/3/reference/index.html)
- [PEP 8, the style guide for Python code](https://peps.python.org/pep-0008/)

## How this was built

Prepared with the help of Claude Code (Anthropic); reviewed and run by me.

## Licence

[MIT](LICENSE) © 2026 Kalala Gaël Kapia
