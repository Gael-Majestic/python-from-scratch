# Lecture 8 - nested loops: for each round of the outer loop, the inner loop runs completely.
# Run:  python lectures/08-for-loops-and-range/examples/nested_loops.py

print("Multiplication table 1-5:")
print("     " + "".join(f"{col:>4}" for col in range(1, 6)))
rounds = 0
for row in range(1, 6):
    line = f"{row:>3} |"
    for col in range(1, 6):
        line += f"{row * col:>4}"
        rounds += 1
    print(line)
print(f"The inner block ran {rounds} times (5 rows x 5 columns).")

print("\nA triangle of stars:")
for row in range(1, 6):
    print("  " + "*" * row)

print("\nAll pairs of players for a tournament (each pair once):")
players = ["Amara", "Ben", "Chen", "Dineo"]
pairs = 0
for i in range(len(players)):
    for j in range(i + 1, len(players)):  # start after i, so no repeats and no one plays themselves
        print(f"  {players[i]} vs {players[j]}")
        pairs += 1
print(f"{pairs} matches for {len(players)} players")

assert rounds == 25 and pairs == 6
