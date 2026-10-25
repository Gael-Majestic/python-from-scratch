# Lecture 4 - solutions to the exercises.
# Run:  python lectures/04-strings/solutions.py

# Exercise 1 - initials
full_name = "kalala gael kapia"
parts = full_name.split()  # ['kalala', 'gael', 'kapia']
initials = ".".join(part[0].upper() for part in parts) + "."
# Without the 'for' (lecture 8), the same idea one by one:
#   initials = parts[0][0].upper() + "." + parts[1][0].upper() + "." + parts[2][0].upper() + "."
print(f"Exercise 1: {full_name!r} -> {initials!r}")
assert initials == "K.G.K."

# Exercise 2 - palindromes
print("\nExercise 2")
for word in ["level", "Racecar", "python"]:
    normal = word.lower()
    is_palindrome = normal == normal[::-1]
    print(f"  {word!r:<10} reversed is {word[::-1]!r:<10} palindrome: {is_palindrome}")
assert "racecar" == "racecar"[::-1] and "python" != "python"[::-1]

# Exercise 3 - hide a card number
card = "4539 1488 0343 6467"
masked = "**** **** **** " + card[-4:]
print(f"\nExercise 3: {card} -> {masked}")
assert masked == "**** **** **** 6467"

# Exercise 4 - e-mail parts
raw = "  Thandi.Nkosi@UCT.ac.za "
email = raw.strip().lower()
at = email.find("@")
user, domain = email[:at], email[at + 1 :]
# or: user, domain = email.split("@")
print(f"\nExercise 4: {email!r}: user {user!r}, domain {domain!r}")
assert (email, user, domain) == ("thandi.nkosi@uct.ac.za", "thandi.nkosi", "uct.ac.za")

# Exercise 5 - price list
print("\nExercise 5")
products = [("Laptop", 12999.0), ("Mouse", 249.5), ("Monitor", 3499.99)]
lines = [f"{name:<12}{price:>12,.2f}" for name, price in products]
for line in lines:
    print(line)
assert lines[0] == "Laptop         12,999.00" and all(len(line) == 24 for line in lines)

print("\nAll lecture 4 solutions check out.")
