# Lecture 4 · Strings

## In this lecture you will learn

- how text is stored as a **sequence of characters**, each with a position (index);
- **indexing** and **slicing**, with positive and negative positions;
- why strings are **immutable**, and what string methods really return;
- the most useful string methods, and `split` / `join`;
- **f-strings** for building and formatting text.

## 1. A string is a sequence of characters

A string is text between quotes. Python stores it as an ordered sequence of characters, and every
character has a **position**, called its **index**, starting at **0**:

```text
 text = "PYTHON"

  character:   P    Y    T    H    O    N
  index:       0    1    2    3    4    5
  from end:   -6   -5   -4   -3   -2   -1
```

```python
text[0]  # 'P'   the first character
text[5]  # 'N'   the last one (length 6, so the last index is 5)
text[-1]  # 'N'   negative indexes count from the end
len(text)  # 6
text[6]  # IndexError: string index out of range
```

Why start at 0? Think of the index as "how many characters to skip from the start": skip 0 to get the
first. You will get used to it quickly, and every mainstream language does the same.

## 2. Slicing: taking a piece

`text[start:stop]` gives the characters from `start` **up to but not including** `stop`. Picture the
indexes as positions **between** the characters:

```text
   | P | Y | T | H | O | N |
   0   1   2   3   4   5   6

 text[1:4]  →  from line 1 to line 4  →  "YTH"
 text[:2]   →  from the start to 2    →  "PY"
 text[3:]   →  from 3 to the end      →  "HON"
 text[-3:]  →  the last three         →  "HON"
```

A third number is the **step**: `text[::2]` takes every second character (`"PTO"`), and `text[::-1]`
walks backwards, which **reverses** the string (`"NOHTYP"`). Slices never raise an `IndexError`:
`text[2:100]` just stops at the end.

**Why "up to but not including"?** Because then `text[:k] + text[k:]` is always the whole string, and
`text[a:b]` has exactly `b - a` characters.

## 3. Strings cannot be changed (immutable)

```python
name = "thandi"
name[0] = "T"  # TypeError: 'str' object does not support item assignment
```

You cannot change a character inside a string. Methods like `upper()` do not change the string either:
they **build a new string** and return it. The original is untouched unless you tie the name to the
new one:

```python
name = "thandi"
name.upper()  # returns "THANDI", but nobody keeps it: lost
print(name)  # thandi
name = name.upper()  # tie the name to the new string
print(name)  # THANDI
```

```text
 before:  name ──► "thandi"
 after name = name.upper():
          name ──► "THANDI"        "thandi" (no name points to it any more; Python frees it)
```

Forgetting to keep the result (`name.upper()` on its own line) is a classic beginner bug: the code
runs, nothing changes.

## 4. Useful string methods

| Method | Does | Example | Result |
|---|---|---|---|
| `s.upper()`, `s.lower()` | change case | `"Cape Town".upper()` | `"CAPE TOWN"` |
| `s.title()`, `s.capitalize()` | first letters upper | `"cape town".title()` | `"Cape Town"` |
| `s.strip()` | remove spaces at both ends | `"  hi \n".strip()` | `"hi"` |
| `s.replace(a, b)` | replace every `a` with `b` | `"1,500".replace(",", "")` | `"1500"` |
| `s.find(x)` | index of `x`, or `-1` | `"banana".find("n")` | `2` |
| `s.count(x)` | how many times | `"banana".count("a")` | `3` |
| `s.startswith(x)`, `s.endswith(x)` | check the ends | `"report.pdf".endswith(".pdf")` | `True` |
| `x in s` | contains? (an operator) | `"@" in "a@b.com"` | `True` |
| `s.isdigit()`, `s.isalpha()` | only digits / letters? | `"2026".isdigit()` | `True` |
| `s.split(sep)` | cut into a list of pieces | `"a,b,c".split(",")` | `["a", "b", "c"]` |
| `sep.join(list)` | glue pieces with `sep` | `"-".join(["a", "b"])` | `"a-b"` |

`split` and `join` are opposites: `split` turns text into a list of words (lists are lecture 9), `join`
turns a list of words into text. Note that `join` is called on the **separator**: `", ".join(names)`.

Methods can be **chained**, each working on the result of the previous one:

```python
raw = "   THANDI@Example.COM  "
email = raw.strip().lower()  # "thandi@example.com"
```

## 5. f-strings: building text

An **f-string** has an `f` before the quote and expressions in `{ }`, which are replaced by their
values:

```python
name, mark = "Thandi", 87.456
print(f"{name} scored {mark}%")  # Thandi scored 87.456%
print(f"{name} scored {mark:.1f}%")  # Thandi scored 87.5%   (1 decimal)
print(f"{1234567:,}")  # 1,234,567             (thousands separator)
print(f"[{name:<10}] [{name:>10}] [{name:^10}]")
#        [Thandi    ] [    Thandi] [  Thandi  ]   (left, right, centre in 10 characters)
print(f"{7:03d}")  # 007                   (pad with zeros)
print(f"{0.153:.1%}")  # 15.3%
```

After the colon comes the **format specification**: width, alignment (`<` `>` `^`), and the kind of
number (`.2f` two decimals, `,` separators, `%` percent, `d` integer). With these you can print neat
tables, receipts and reports.

## 6. Special characters

Inside a string, a backslash starts an **escape sequence**: `\n` new line, `\t` tab, `\\` a backslash,
`\"` a quote. Triple quotes `"""..."""` allow text over several lines. Strings are **Unicode**, so
`"Gaël"`, `"Ζεύς"` and emoji all work; `len("Gaël")` is 4.

## Examples

- [`examples/indexing_and_slicing.py`](examples/indexing_and_slicing.py): prints the index ruler and
  many slices of one word.
- [`examples/cleaning_text.py`](examples/cleaning_text.py): cleaning messy user input with `strip`,
  `lower`, `replace`, `split` and `join`, and the "forgot to keep the result" bug.
- [`examples/receipt.py`](examples/receipt.py): a shop receipt with aligned columns using f-string
  formatting.

## How to think about it

- **Draw the ruler.** For any index or slice, write the characters with the indexes between them.
  Slicing questions become counting questions.
- **Methods return new strings.** Every time you call a string method, ask "where does the result go?".
  If nothing catches it, it is lost.
- **Clean input first, then compare.** User input has stray spaces and random capitals; normalise it
  (`.strip().lower()`) before you test it.

## Common mistakes

- `text[len(text)]`: the last index is `len(text) - 1`.
- `s.upper()` on its own line, expecting `s` to change.
- `"Total: " + 42`: you cannot add text and a number; use an f-string, `f"Total: {42}"`.
- `", ".join(["a", 1])`: `join` needs strings only.

## Exercises

1. **Initials.** From `"kalala gael kapia"` produce `"K.G.K."`.
2. **Palindrome.** Reverse a word with slicing and check whether it is a palindrome (`"level"`,
   `"racecar"`, `"python"`), ignoring capitals.
3. **Hide a card number.** Turn `"4539 1488 0343 6467"` into `"**** **** **** 6467"`.
4. **E-mail parts.** From `"  Thandi.Nkosi@UCT.ac.za "` get the clean lowercase address, the user name
   (before `@`) and the domain (after `@`).
5. **Price list.** Print three products and prices as a table: names left-aligned in 12 characters,
   prices right-aligned with two decimals and a thousands separator.

Solutions: [`solutions.py`](solutions.py)

## Summary

- A string is a sequence of characters; indexes start at 0, negative indexes count from the end.
- `s[start:stop:step]`: stop is excluded; `s[::-1]` reverses.
- Strings are immutable: methods return **new** strings, so keep the result.
- `split` cuts text into pieces, `join` glues pieces together.
- f-strings build text: `f"{value:<10}"`, `f"{price:,.2f}"`, `f"{rate:.1%}"`.

## Official documentation

- [The Python Tutorial, 3.1.2. Text](https://docs.python.org/3/tutorial/introduction.html#text)
- [String methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Format specification mini-language](https://docs.python.org/3/library/string.html#format-specification-mini-language)
- [The Python Tutorial, 7.1. Fancier output formatting](https://docs.python.org/3/tutorial/inputoutput.html#fancier-output-formatting)

[Course index](../../README.md) · Previous: [Lecture 3](../03-operators-and-expressions/README.md) ·
Next: [Lecture 5 · Input, output and type conversion](../05-input-output-and-conversion/README.md)
