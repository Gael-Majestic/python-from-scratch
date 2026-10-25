# Lecture 7 · `while` loops: repeating while a condition holds

## In this lecture you will learn

- how `while` repeats a block **as long as** a condition is true;
- how to trace a loop round by round with a **trace table**;
- the classic loop patterns: **counter**, **accumulator**, **sentinel**, **input validation**;
- `break` and `continue`;
- why loops run forever, and the **off-by-one** error.

## 1. Anatomy of a `while` loop

```python
count = 3
while count > 0:
    print(count)
    count = count - 1
print("Lift off!")
```

```mermaid
flowchart TD
    A["count = 3"] --> B{"count > 0 ?"}
    B -- True --> C["print(count)<br/>count = count - 1"]
    C --> B
    B -- False --> D["print('Lift off!')"]
```

Python checks the condition; if it is true, it runs the block, then **goes back up and checks again**.
The first time the condition is false, it skips the block and continues after the loop. Each pass
through the block is called an **iteration**.

Every working `while` loop has three parts:

1. **initialise** the variable the condition depends on (`count = 3`);
2. **test** it in the condition (`count > 0`);
3. **change** it inside the block (`count = count - 1`), so the condition eventually becomes false.

## 2. Tracing a loop

A trace table with one row per check of the condition makes any loop understandable:

| iteration | `count` before | `count > 0`? | prints | `count` after |
|---|---|---|---|---|
| 1 | 3 | True | 3 | 2 |
| 2 | 2 | True | 2 | 1 |
| 3 | 1 | True | 1 | 0 |
| – | 0 | **False** → leave the loop | | |

Then `Lift off!` is printed. The condition was checked **four** times but the block ran **three** times.

## 3. Loop patterns

Most loops you will ever write are one of a few patterns. Recognising them is half of programming.

**Counter**: count how many times something happens.

```python
n, steps = 100, 0
while n > 1:
    n = n // 2
    steps += 1  # how many halvings until we reach 1?  -> 6
```

**Accumulator**: build up a total step by step.

```python
total, k = 0, 1
while k <= 100:
    total += k  # total = 1 + 2 + ... + 100 = 5050
    k += 1
```

**Run until a goal is reached** (you do not know in advance how many times):

```python
balance, years = 10_000, 0
while balance < 20_000:  # how many years until the money doubles at 8% a year?
    balance *= 1.08
    years += 1  # -> 10 years
```

This is exactly where `while` shines: the number of iterations is not known before the loop starts.

**Sentinel**: keep reading values until a special "stop" value appears.

```python
total = 0
value = input("Number (0 to stop): ")
while value != "0":
    total += int(value)
    value = input("Number (0 to stop): ")
print(total)
```

**Input validation**: ask again until the answer is acceptable.

```python
answer = input("Pick 1-10: ")
while not (answer.isdigit() and 1 <= int(answer) <= 10):
    answer = input("Please type a whole number from 1 to 10: ")
```

## 4. `break` and `continue`

- `break` leaves the loop **immediately**, whatever the condition says.
- `continue` skips the rest of this iteration and **goes back to the condition**.

```python
while True:  # "loop forever"... until break
    command = input("> ")
    if command == "quit":
        break  # the only way out
    if command == "":
        continue  # ignore empty lines, ask again
    print(f"You said {command}")
```

`while True` with `break` is a common, readable pattern when the exit test fits best in the middle of
the loop. Use it with care: make sure some path reaches the `break`.

## 5. When loops go wrong

**Infinite loops.** If nothing in the block changes the condition, it stays true forever:

```python
count = 3
while count > 0:
    print(count)  # count never changes: prints 3 forever
```

Stop a runaway program with **Ctrl+C** in the terminal. Then check the three parts: initialise, test,
**change**.

**Off-by-one errors.** The loop runs one time too many or too few, usually because of `<` versus `<=`
or where the counter is increased. `while k < 100` stops before adding 100. Trace the first and the
**last** iterations to catch these.

## Examples

- [`examples/countdown_trace.py`](examples/countdown_trace.py): the countdown with its trace table
  printed by the program itself.
- [`examples/loop_patterns.py`](examples/loop_patterns.py): counter, accumulator, goal and sentinel
  patterns, each with its result checked.
- [`examples/guess_the_number.py`](examples/guess_the_number.py): the computer guesses a secret number
  by halving the range, a first taste of an algorithm (lecture 14).

## How to think about it

- **Ask "how do I know when to stop?"** before writing a loop. If you can answer with "after exactly N
  times", lecture 8's `for` loop is often simpler. If the answer is "when something happens", use
  `while`.
- **Check the three parts** (initialise, test, change) every time.
- **Trace the edges**: the first iteration, the last iteration, and the case where the loop runs zero
  times (what if `count` starts at 0?).

## Common mistakes

- Forgetting to update the loop variable: infinite loop.
- Updating it in the wrong place (after a `continue`, so the update is skipped): infinite loop.
- `<` versus `<=`: off by one.
- Re-initialising inside the loop: `total = 0` inside the block resets the total every time.

## Exercises

1. **Sum 1 to 100** with a `while` loop. Then the sum of the even numbers from 2 to 100.
2. **Digits.** Count the digits of a positive integer, and build its reverse (`4732` → `2374`), using
   `% 10` and `// 10` in a loop.
3. **Collatz.** Start with `n = 27`. Repeat: if `n` is even, halve it; otherwise `n = 3n + 1`. How many
   steps until `n` is 1, and what is the largest value reached?
4. **Savings goal.** You save R500 a month, and the balance earns 0.5% interest a month. After how many
   months do you have at least R10,000?
5. **Validation.** Simulate a user who types `"abc"`, `"15"`, `"7"`: keep asking until the answer is a
   whole number from 1 to 10, counting the attempts.
6. **Find the bug.** Why does this never end? `i = 0` / `while i < 10:` / `if i % 2 == 0:` /
  `continue` / `i += 1`. Fix it.

Solutions: [`solutions.py`](solutions.py)

## Summary

- `while condition:` repeats the block while the condition is true, checking before each iteration.
- Initialise, test, change: miss "change" and the loop never ends (Ctrl+C stops it).
- Patterns: counter, accumulator, run-until-goal, sentinel, validation.
- `break` leaves the loop; `continue` jumps to the next check.
- Trace the first and last iterations to catch off-by-one errors.

## Official documentation

- [The Python Tutorial, 3.2. First steps towards programming (`while`)](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming)
- [The Python Tutorial, 4.4. `break` and `continue`](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements-and-else-clauses-on-loops)
- [Language Reference, 8.2. The `while` statement](https://docs.python.org/3/reference/compound_stmts.html#the-while-statement)

[Course index](../../README.md) · Previous: [Lecture 6](../06-making-decisions/README.md) ·
Next: [Lecture 8 · `for` loops and `range`](../08-for-loops-and-range/README.md)
