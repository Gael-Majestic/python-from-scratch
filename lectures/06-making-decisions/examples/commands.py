# Lecture 6 - the match statement and the conditional expression.
# Run:  python lectures/06-making-decisions/examples/commands.py

print("A menu with match:")
replies = {}
for command in ["start", "STOP", "quit", "help", "dance"]:
    match command.lower():
        case "start":
            reply = "Starting the engine"
        case "stop" | "quit":  # either value matches this case
            reply = "Stopping"
        case "help":
            reply = "Commands: start, stop, quit, help"
        case _:  # anything else
            reply = f"Unknown command {command!r}"
    replies[command] = reply
    print(f"  {command!r:<8} -> {reply}")

print("\nThe same with if/elif, for comparison:")
command = "quit"
if command == "start":
    reply = "Starting the engine"
elif command == "stop" or command == "quit":
    reply = "Stopping"
else:
    reply = "Unknown"
print(f"  {command!r} -> {reply}")

print("\nThe conditional expression: one value or another, in one line")
for age in [15, 18, 42]:
    status = "adult" if age >= 18 else "minor"
    print(f"  age {age:>2}: {status}")

items = 1
print(f"\n  You have {items} item{'' if items == 1 else 's'} in your basket.")
items = 3
print(f"  You have {items} item{'' if items == 1 else 's'} in your basket.")

assert replies["STOP"] == "Stopping" and replies["dance"].startswith("Unknown")
