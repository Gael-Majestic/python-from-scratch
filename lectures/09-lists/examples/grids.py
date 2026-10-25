# Lecture 9 - lists of lists: a tic-tac-toe board, and the [[0] * 3] * 3 trap.
# Run:  python lectures/09-lists/examples/grids.py

board = [
    ["X", "O", " "],
    [" ", "X", "O"],
    ["O", " ", "X"],
]


def show(grid):
    for row in grid:
        print("   " + " | ".join(row))


print("The board (board[row][col]):")
show(board)
print(f"board[1][2] = {board[1][2]!r}  (row 1, column 2)")

winner = None
for row in board:  # a row is a win if all three cells are the same and not empty
    if row[0] != " " and row[0] == row[1] == row[2]:
        winner = row[0]
diagonal = [board[i][i] for i in range(3)]  # (0,0), (1,1), (2,2)
if diagonal[0] != " " and diagonal.count(diagonal[0]) == 3:
    winner = diagonal[0]
print(f"main diagonal: {diagonal} -> winner: {winner}")
assert winner == "X"

print("\nThe trap: [[' '] * 3] * 3 repeats the SAME row three times")
wrong = [[" "] * 3] * 3
wrong[0][0] = "X"
show(wrong)
print(f"  all rows are one list: {wrong[0] is wrong[1] is wrong[2]}")

print("\nThe right way: build a new row each time")
right = []
for _ in range(3):
    right.append([" "] * 3)  # a fresh list on every round
right[0][0] = "X"
show(right)
print(f"  rows are separate lists: {right[0] is not right[1]}")

assert wrong[2][0] == "X" and right[2][0] == " "
