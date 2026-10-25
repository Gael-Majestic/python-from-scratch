# Lecture 12 - watching the jumps: functions that announce when they start and when they return.
# Run:  python lectures/12-functions/examples/call_flow.py

depth = 0  # how deep we are in calls, used only to indent the messages


def announce(text):
    print("    " * depth + text)


def square(n):
    global depth  # (global is explained in lecture 13; here it just lets us count the depth)
    announce(f"-> enter square(n={n})")
    result = n * n
    announce(f"<- return {result} from square")
    return result


def sum_of_squares(a, b):
    global depth
    announce(f"-> enter sum_of_squares(a={a}, b={b})")
    depth += 1
    first = square(a)  # jump into square, come back with a value
    second = square(b)  # jump again
    depth -= 1
    total = first + second
    announce(f"<- return {total} from sum_of_squares")
    return total


announce("main: calling sum_of_squares(3, 4)")
depth += 1
answer = sum_of_squares(3, 4)
depth -= 1
announce(f"main: back with the value {answer}")

print("\nThe call sum_of_squares(3, 4) was replaced by its result:")
print("  answer = sum_of_squares(3, 4)")
print("  answer = square(3) + square(4)  ->  9 + 16")
print(f"  answer = {answer}")

assert answer == 25
