# Lecture 11 - a phone book: the basic dictionary operations.
# Run:  python lectures/11-dictionaries/examples/phone_book.py

phone = {
    "Thandi": "082 555 0101",
    "Ben": "071 555 0199",
    "Chen": "060 555 0142",
}
print(f"phone book: {phone}")
print(f"phone['Ben'] = {phone['Ben']!r}")

phone["Dineo"] = "083 555 0177"  # new key: added
phone["Ben"] = "072 555 0100"  # existing key: value replaced
print(f"\nafter adding Dineo and changing Ben: {phone}")

del phone["Chen"]
removed = phone.pop("Dineo")
print(f"after del phone['Chen'] and pop('Dineo') (which returned {removed!r}): {phone}")

print("\nMissing keys:")
try:
    phone["Erik"]
except KeyError as error:
    print(f"  phone['Erik'] -> KeyError: {error}")
print(f"  phone.get('Erik') -> {phone.get('Erik')!r}")
print(f"  phone.get('Erik', 'unknown') -> {phone.get('Erik', 'unknown')!r}")
print(f"  'Thandi' in phone -> {'Thandi' in phone}  ('in' checks the KEYS)")
number = "082 555 0101"
print(f"  {number!r} in phone -> {number in phone}")
print(f"  {number!r} in phone.values() -> {number in phone.values()}")

print("\nThree ways to loop:")
print(f"  keys:   {[name for name in phone]}")
print(f"  values: {list(phone.values())}")
print("  items:")
for name, number in phone.items():
    print(f"    {name:<7} {number}")

assert phone == {"Thandi": "082 555 0101", "Ben": "072 555 0100"} and removed == "083 555 0177"
assert phone.get("Erik", "unknown") == "unknown"
