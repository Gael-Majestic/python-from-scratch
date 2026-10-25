# Lecture 15 - watching recursion go down the call stack and come back up.
# Run:  python lectures/15-recursion/examples/factorial_stack.py


def factorial(n, depth=0):
    indent = "    " * depth
    if n == 0:
        print(f"{indent}factorial(0) = 1   <- base case, no further call")
        return 1
    print(f"{indent}factorial({n}) = {n} * factorial({n - 1})   ... waiting")
    smaller = factorial(n - 1, depth + 1)  # the same problem, one step smaller
    result = n * smaller
    print(f"{indent}factorial({n}) = {n} * {smaller} = {result}   <- returns")
    return result


answer = factorial(4)
print(f"\nfactorial(4) = {answer}")

print("\nEach call had its own n, in its own frame on the stack.")
print("The deepest point had 5 calls waiting at once: factorial(4), (3), (2), (1) and (0).")

assert answer == 24
