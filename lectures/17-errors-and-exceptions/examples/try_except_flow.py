# Lecture 17 - which blocks of try / except / else / finally run?
# Run:  python lectures/17-errors-and-exceptions/examples/try_except_flow.py


def average(values):
    """Return the average of values, showing which blocks run."""
    ran = []
    result = None
    try:
        ran.append("try")
        result = sum(values) / len(values)
    except ZeroDivisionError:
        ran.append("except ZeroDivisionError")
    except TypeError as error:
        ran.append(f"except TypeError ({error})")
    else:
        ran.append("else")
    finally:
        ran.append("finally")
    return result, ran


cases = {"[10, 20, 30]": [10, 20, 30], "[] (empty)": [], "[10, 'twenty']": [10, "twenty"]}
for label, values in cases.items():
    result, ran = average(values)
    print(f"average({label})")
    print(f"  blocks that ran: {' -> '.join(ran)}")
    print(f"  result: {result}\n")

print("An exception no except block matches still runs finally, then continues upwards:")


def strict():
    try:
        return {}["missing"]  # KeyError: not handled below
    except ValueError:
        return "never"
    finally:
        print("  finally ran")


try:
    strict()
except KeyError as error:
    print(f"  ...and the KeyError reached the caller: {error!r}")

assert average([10, 20, 30]) == (20, ["try", "else", "finally"])
assert average([])[1] == ["try", "except ZeroDivisionError", "finally"]
