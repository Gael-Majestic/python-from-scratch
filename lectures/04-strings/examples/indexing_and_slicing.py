# Lecture 4 - indexing and slicing, with a printed ruler.
# Run:  python lectures/04-strings/examples/indexing_and_slicing.py

text = "PYTHON"

print("The index ruler:")
print("  character: " + "".join(f"{ch:>4}" for ch in text))
print("  index:     " + "".join(f"{i:>4}" for i in range(len(text))))
print("  from end:  " + "".join(f"{i - len(text):>4}" for i in range(len(text))))

print("\nIndexing:")
for expression in ["text[0]", "text[5]", "text[-1]", "text[-6]", "len(text)"]:
    print(f"  {expression:<10} = {eval(expression)!r}")

print("\nSlicing (stop is NOT included):")
for expression in [
    "text[1:4]",
    "text[:2]",
    "text[3:]",
    "text[-3:]",
    "text[::2]",
    "text[::-1]",
    "text[2:100]",
]:
    print(f"  {expression:<12} = {eval(expression)!r}")

print("\ntext[:k] + text[k:] is always the whole string:")
for k in range(len(text) + 1):
    print(f"  k = {k}:  {text[:k]!r:<9} + {text[k:]!r:<9} = {text[:k] + text[k:]!r}")
    assert text[:k] + text[k:] == text

print("\nAsking for a position that does not exist:")
try:
    text[6]
except IndexError as error:
    print(f"  text[6] -> IndexError: {error}")

assert text[1:4] == "YTH" and text[::-1] == "NOHTYP" and text[-1] == "N"
