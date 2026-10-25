# Lecture 7 - a while loop that prints its own trace table.
# Run:  python lectures/07-while-loops/examples/countdown_trace.py

print("The loop:")
print("  count = 3")
print("  while count > 0:")
print("      print(count)")
print("      count = count - 1")
print()

print(f"{'check':>5}  {'count':>5}  {'count > 0':<10} {'action'}")
count = 3  # 1. initialise
checks = 0
iterations = 0
while True:
    checks += 1
    condition = count > 0  # 2. test
    if not condition:
        print(f"{checks:>5}  {count:>5}  {condition!s:<10} leave the loop")
        break
    iterations += 1
    print(f"{checks:>5}  {count:>5}  {condition!s:<10} print {count}, then count = {count - 1}")
    count = count - 1  # 3. change
print("Lift off!")

print(f"\nThe condition was checked {checks} times; the block ran {iterations} times.")
assert (checks, iterations, count) == (4, 3, 0)
