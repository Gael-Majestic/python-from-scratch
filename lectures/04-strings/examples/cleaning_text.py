# Lecture 4 - cleaning messy text with string methods.
# Run:  python lectures/04-strings/examples/cleaning_text.py

raw_email = "   THANDI.Nkosi@Example.COM  \n"
print(f"raw input:      {raw_email!r}")
email = raw_email.strip().lower()  # methods can be chained: each works on the previous result
print(f"cleaned:        {email!r}")

user, domain = email.split("@")
print(f"user / domain:  {user!r} / {domain!r}")

raw_amount = "R 12,500.00"
amount = float(raw_amount.replace("R", "").replace(",", "").strip())
print(f"\n{raw_amount!r} -> {amount}")

sentence = "the quick brown fox jumps over the lazy dog"
words = sentence.split()  # split on any run of spaces
print(f"\nwords:          {words}")
print(f"word count:     {len(words)}")
print(f"title case:     {sentence.title()}")
print(f"joined with -:  {'-'.join(words)}")
print(f"'the' appears   {sentence.count('the')} times; 'fox' starts at index {sentence.find('fox')}")

print("\nThe classic bug: calling a method without keeping its result")
name = "thandi"
name.upper()  # the new string "THANDI" is created... and immediately lost
print(f"  after name.upper():         name = {name!r}")
name = name.upper()  # tie the name to the new string
print(f"  after name = name.upper():  name = {name!r}")

print("\nStrings cannot be changed in place:")
try:
    name[0] = "t"
except TypeError as error:
    print(f"  name[0] = 't' -> TypeError: {error}")
fixed = "t" + name[1:]  # build a new string instead
print(f"  build a new one instead: 't' + name[1:] = {fixed!r}")

assert email == "thandi.nkosi@example.com" and domain == "example.com"
assert amount == 12500.0 and len(words) == 9 and name == "THANDI"
