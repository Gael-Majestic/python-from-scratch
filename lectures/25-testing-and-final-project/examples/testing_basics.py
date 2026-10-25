# Lecture 25 - what a test is, and how tests catch a bug.
#
# A test is a small function that calls your code with a known input and checks the result.
# pytest finds functions named test_..., runs them, and reports which failed. Here we run them with a
# tiny home-made runner so that you can see exactly what happens; with pytest you would just type
# "pytest" in the terminal.
#
# Run:  python lectures/25-testing-and-final-project/examples/testing_basics.py


def median_buggy(numbers):
    """The middle value of a list. (This version has a bug.)"""
    ordered = sorted(numbers)
    return ordered[len(ordered) // 2]


def median(numbers):
    """The middle value; for an even number of values, the average of the two middle ones."""
    if not numbers:
        raise ValueError("median of an empty list")
    ordered = sorted(numbers)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def make_tests(function):
    """The tests, written once and run against both versions."""

    def test_odd_length():
        assert function([3, 1, 2]) == 2

    def test_even_length():
        assert function([4, 1, 3, 2]) == 2.5  # the edge case the buggy version gets wrong

    def test_single_value():
        assert function([7]) == 7

    def test_unsorted_input():
        assert function([10, 2, 38, 23, 38, 23, 21]) == 23

    def test_empty_list_raises():
        try:
            function([])
        except ValueError:
            return  # expected: the test passes
        raise AssertionError("expected ValueError for an empty list")

    return [test_odd_length, test_even_length, test_single_value, test_unsorted_input, test_empty_list_raises]


def run(tests):
    """A tiny version of what pytest does: run each test, report PASS or FAIL."""
    failures = 0
    for test in tests:
        try:
            test()
            print(f"  PASS  {test.__name__}")
        except Exception as error:  # noqa: BLE001 - a test runner reports every kind of failure
            failures += 1
            print(f"  FAIL  {test.__name__}: {type(error).__name__} {error}")
    print(f"  {len(tests) - failures} passed, {failures} failed")
    return failures


print("Running the tests against median_buggy:")
buggy_failures = run(make_tests(median_buggy))
print("\nRunning the same tests against the fixed median:")
fixed_failures = run(make_tests(median))

print("\nThe failing tests named the problems exactly: even-length lists, and the empty list.")
print("With pytest, the tests would live in test_median.py and you would run:  pytest -v")
assert buggy_failures == 2 and fixed_failures == 0
