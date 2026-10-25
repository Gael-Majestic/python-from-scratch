# Lecture 3 · Operators and expressions

## In this lecture you will learn

- the arithmetic operators, including the two that beginners underestimate: `//` and `%`;
- how Python decides **which part of an expression to calculate first**;
- comparisons, which produce `True` or `False`;
- the logical operators `and`, `or`, `not`, with truth tables, and **short-circuiting**;
- the classic logic mistakes and how to avoid them.

## 1. Expressions

An **expression** is anything Python can work out to a single value: `3 + 4`, `price * 1.15`,
`age >= 18`. Python **evaluates** it, step by step, until one value is left. A **statement** is a
complete instruction, like `total = price * 1.15` (assign the value of an expression to a name).

## 2. Arithmetic

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | addition | `7 + 2` | `9` |
| `-` | subtraction | `7 - 2` | `5` |
| `*` | multiplication | `7 * 2` | `14` |
| `/` | division (always gives a `float`) | `7 / 2` | `3.5` |
| `//` | floor division: how many whole times | `7 // 2` | `3` |
| `%` | remainder (modulo): what is left over | `7 % 2` | `1` |
| `**` | power | `7 ** 2` | `49` |

### `//` and `%`: sharing sweets

17 sweets shared between 5 children: each child gets `17 // 5 = 3` sweets, and `17 % 5 = 2` are left.

```text
17 sweets:  ●●●●● ●●●●● ●●●●● ●●
            └ 5 ┘ └ 5 ┘ └ 5 ┘ └ remainder 2
            3 full groups  →  17 // 5 = 3,   17 % 5 = 2
            check: 3 * 5 + 2 = 17
```

These two operators solve a surprising number of everyday problems:

| Problem | Expression |
|---|---|
| Is `n` even? | `n % 2 == 0` |
| Is `n` divisible by 3? | `n % 3 == 0` |
| Last digit of `n` | `n % 10` |
| Remove the last digit | `n // 10` |
| 135 minutes in hours and minutes | `135 // 60` = 2 h, `135 % 60` = 15 min |
| What time is it 5 hours after 22:00? | `(22 + 5) % 24` = 3 |

The last one is "wrap-around": `%` keeps a value inside a range, like the hands of a clock.

## 3. Which part is calculated first? (precedence)

Python follows the same rules as mathematics, from highest to lowest priority:

| Priority | Operators |
|---|---|
| 1 | `( )` parentheses |
| 2 | `**` |
| 3 | `-x` (negation) |
| 4 | `*  /  //  %` (left to right) |
| 5 | `+  -` (left to right) |
| 6 | comparisons `==  !=  <  <=  >  >=` |
| 7 | `not` |
| 8 | `and` |
| 9 | `or` |

`2 + 3 * 4 ** 2` is evaluated like this tree, from the bottom up:

```text
            +                     step 1:  4 ** 2      = 16
          /   \                   step 2:  3 * 16      = 48
         2     *                  step 3:  2 + 48      = 50
             /   \
            3     **
                 /  \
                4    2
```

**Advice:** when in doubt, add parentheses. `(2 + 3) * 4` and `2 + (3 * 4)` say exactly what you mean,
and the next reader does not need to remember the table.

## 4. Comparisons produce `True` or `False`

```python
>>> 18 >= 18
True
>>> "apple" == "Apple"
False                 # comparisons of text are case-sensitive
>>> 3 != 4
True
```

`=` **assigns**, `==` **compares**. Mixing them up is the most common beginner mistake of all.

Python allows chained comparisons, which read like mathematics: `0 <= mark <= 100` means
`0 <= mark and mark <= 100`.

## 5. `and`, `or`, `not`

Logical operators combine `True`/`False` values:

| `a` | `b` | `a and b` | `a or b` |
|---|---|---|---|
| True | True | **True** | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | **False** |

- `and` is `True` only if **both** sides are true ("I need a ticket **and** an ID to enter").
- `or` is `True` if **at least one** side is true ("pay by card **or** cash").
- `not` flips: `not True` is `False`.

Example: may a student write the exam?

```python
attended = 0.85  # attendance rate
paid = True
may_write = attended >= 0.8 and paid
```

### Short-circuiting

Python stops evaluating as soon as the answer is known: in `a and b`, if `a` is false the result is
false whatever `b` is, so `b` is **never evaluated**; in `a or b`, if `a` is true, `b` is skipped. This
is useful for guarding:

```python
count != 0 and total / count > 50  # never divides by zero
```

### Truthiness

Any value can be used where a `True`/`False` is expected. **Empty or zero values count as false**
(`0`, `0.0`, `""`, `None`, and empty collections), everything else counts as true. So `if name:` means
"if name is not empty".

## 6. Classic logic mistakes

- `if answer == "yes" or "y":` is **always true**. Python reads it as `(answer == "yes") or ("y")`,
  and `"y"` is a non-empty string, which counts as true. Write `answer == "yes" or answer == "y"`,
  or `answer in ("yes", "y")`.
- `not a and b` means `(not a) and b`, not `not (a and b)`. Use parentheses.
- De Morgan's laws, useful when simplifying conditions: `not (a and b)` equals `not a or not b`, and
  `not (a or b)` equals `not a and not b`.

## Examples

- [`examples/division_and_remainder.py`](examples/division_and_remainder.py): even/odd, digits, time
  conversion and clock arithmetic with `//` and `%`.
- [`examples/evaluation_order.py`](examples/evaluation_order.py): an expression evaluated step by step,
  and how parentheses change the result.
- [`examples/logic.py`](examples/logic.py): truth tables, short-circuiting, truthiness, and the
  `== "yes" or "y"` trap.

## How to think about it

- **Evaluate like Python:** find the operator with the highest priority, compute it, replace it by its
  value, repeat. Do this on paper for any expression that surprises you.
- **Name sub-conditions.** `is_adult = age >= 18` and `has_ticket = ...` then `may_enter = is_adult and
  has_ticket` is easier to read and debug than one long line.
- **`//` and `%` come in pairs**: whenever you split something into groups and a rest (hours and
  minutes, pages and lines, rows and columns), you need both.

## Common mistakes

- `=` instead of `==` in a comparison (a `SyntaxError` inside `if`, a silent bug elsewhere).
- Expecting `/` to give a whole number: `10 / 2` is `5.0`. Use `//` for whole-number division.
- `x == 1 or 2` (always true, see above).
- Forgetting that `-3 // 2` is `-2`: floor division rounds **down**, towards minus infinity.

## Exercises

1. **Evaluate by hand**, then check: `10 - 2 * 3`, `(10 - 2) * 3`, `2 ** 3 ** 2`, `17 % 4 + 17 // 4`,
   `not 3 > 2 or 1 > 2`.
2. **Time conversion.** A video lasts 7384 seconds. Compute its length in hours, minutes and seconds
   with `//` and `%`.
3. **Leap year.** A year is a leap year if it is divisible by 4 but not by 100, unless it is also
   divisible by 400. Write one boolean expression and test it on 2024, 1900, 2000 and 2026.
4. **Digits.** For a three-digit number `n`, compute its last digit, its first digit and the sum of its
   digits, using only `//` and `%`.
5. **Fix the trap.** `answer == "yes" or "y"` returns a true value even for `answer = "no"`. Explain why
   and write two correct versions.

Solutions: [`solutions.py`](solutions.py)

## Summary

- `/` always gives a float; `//` counts whole groups; `%` gives what is left over.
- Precedence: parentheses, `**`, `* / // %`, `+ -`, comparisons, `not`, `and`, `or`.
- Comparisons give `True`/`False`; `and`/`or`/`not` combine them; evaluation stops early when the answer
  is known.
- Empty and zero values count as false.

## Official documentation

- [The Python Tutorial, 3.1.1. Numbers](https://docs.python.org/3/tutorial/introduction.html#numbers)
- [Language Reference, 6.17. Operator precedence](https://docs.python.org/3/reference/expressions.html#operator-precedence)
- [Built-in types: truth value testing and boolean operations](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)

[Course index](../../README.md) · Previous: [Lecture 2](../02-values-types-and-variables/README.md) ·
Next: [Lecture 4 · Strings](../04-strings/README.md)
