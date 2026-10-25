# Lecture 1 - print, with several arguments, sep and end.
# Run:  python lectures/01-getting-started/examples/hello.py

print("Hello, world!")

# Several arguments: print puts a space between them.
print("Python", "is", "fun")
print("Total:", 42, "rand")

# sep= changes what goes between the arguments.
print("2026", "10", "25", sep="-")
print("a", "b", "c", sep="")

# end= changes what goes at the end (normally a new line).
print("Loading", end="...")
print("done")

# An empty print() just starts a new line.
print()
print("The end.")
