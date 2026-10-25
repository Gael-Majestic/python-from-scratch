# Lecture 12 - return versus print.
# Run:  python lectures/12-functions/examples/return_vs_print.py


def double_print(x):
    """Show x * 2 on the screen. Gives nothing back."""
    print(f"  (double_print shows {x * 2})")


def double_return(x):
    """Give x * 2 back to the caller."""
    return x * 2


print("Calling double_print(5):")
a = double_print(5)
print(f"  the call gave back: {a!r}")

print("\nCalling double_return(5):")
b = double_return(5)
print(f"  the call gave back: {b!r}")

print("\nOnly the returned value can be used in further calculations:")
print(f"  double_return(5) + 1 = {double_return(5) + 1}")
print(f"  double_return(double_return(5)) = {double_return(double_return(5))}   (a result passed on)")
try:
    a + 1
except TypeError as error:
    print(f"  double_print(5) + 1 -> TypeError: {error}")
    print("  meaning: the function returned None, because it printed instead of returning")

print("\nForgetting the brackets does not call the function:")
not_called = double_return
print(f"  not_called = double_return  ->  {not_called}  (the function itself, nothing computed)")
print(f"  not_called(7) = {not_called(7)}  (now it is called)")

assert a is None and b == 10 and double_return(double_return(5)) == 20
