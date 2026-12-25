"""Day 002: Find the Second Largest Number (Python Basics, Easy).

Scan a list once, tracking the largest and second-largest distinct
values -- a common warm-up for loops and conditionals in ASE interviews.
"""


def second_largest(numbers: list[int]) -> int | None:
    """Return the second-largest distinct value, or None if none exists.

    Examples: [10, 5, 8] -> 8, [7, 7, 7] -> None, [3] -> None.
    """
    largest: int | None = None
    second: int | None = None

    for number in numbers:
        if largest is None or number > largest:
            # The old largest is now the best runner-up.
            second = largest
            largest = number
        elif number != largest and (second is None or number > second):
            second = number

    return second


if __name__ == "__main__":
    test_cases: list[tuple[list[int], int | None]] = [
        ([10, 5, 8, 20], 10),
        ([3, 1, 4, 1, 5], 4),
        ([-5, -2, -9], -5),
        ([7, 7, 7], None),
        ([42], None),
        ([], None),
        ([1, 2], 1),
        ([2, 1], 1),
        ([9, 9, 8], 8),
    ]
    for given, expected in test_cases:
        result = second_largest(given)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}: second_largest({given!r}) = {result!r} (expected {expected!r})")
        assert result == expected
    print("All tests passed.")
