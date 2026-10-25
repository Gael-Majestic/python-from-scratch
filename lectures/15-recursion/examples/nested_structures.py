# Lecture 15 - recursion on nested structures, where it is the natural tool.
# Run:  python lectures/15-recursion/examples/nested_structures.py

folder = {
    "notes.txt": 120,
    "photos": {
        "cat.jpg": 3400,
        "holiday": {"beach.jpg": 5100, "sea.jpg": 4800},
    },
    "cv.pdf": 900,
    "empty": {},
}


def total_size(folder):
    """Size of everything in a folder: files directly, sub-folders recursively."""
    total = 0
    for content in folder.values():
        if isinstance(content, dict):  # a sub-folder: the same problem on a smaller folder
            total += total_size(content)
        else:  # a file: its size (base case)
            total += content
    return total


def show(folder, indent=0):
    """Print the tree, one level deeper for each sub-folder."""
    for name, content in folder.items():
        if isinstance(content, dict):
            print("  " * indent + f"{name}/  ({total_size(content):,} bytes)")
            show(content, indent + 1)
        else:
            print("  " * indent + f"{name}  {content:,} bytes")


def depth(folder):
    """How many levels of folders there are (an empty folder has depth 1)."""
    sub_depths = [depth(content) for content in folder.values() if isinstance(content, dict)]
    return 1 + max(sub_depths, default=0)


show(folder)
print(f"\ntotal size: {total_size(folder):,} bytes, depth: {depth(folder)} levels")


def flatten(nested):
    """[1, [2, [3, 4]], 5] -> [1, 2, 3, 4, 5]"""
    flat = []
    for item in nested:
        if isinstance(item, list):
            flat.extend(flatten(item))  # flatten the inner list, add its items
        else:
            flat.append(item)
    return flat


nested = [1, [2, [3, [4, 5]]], 6, []]
print(f"\nflatten({nested}) = {flatten(nested)}")

print("\nA recursive function without a base case never stops:")


def no_base_case(n):
    return no_base_case(n - 1)


try:
    no_base_case(10)
except RecursionError as error:
    print(f"  RecursionError: {error}")

assert total_size(folder) == 14320 and depth(folder) == 3
assert flatten(nested) == [1, 2, 3, 4, 5, 6]
