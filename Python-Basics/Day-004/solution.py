"""Day 004: Remove Duplicates from a List (Python Basics, Easy).

Walk through the list once, remembering every value already kept in a
set. A value is added to the result only the first time it appears, so
the original order is preserved. Sets give O(1) average membership
checks, which makes this much faster than checking `value in result`
on a list. Deduplicating while keeping order is a common task in
backend code (unique IDs, tags, emails) and in ASE interviews.
"""


def remove_duplicates(numbers: list[int]) -> list[int]:
    """Return a new list with duplicates removed, order preserved.

    Examples: [1, 2, 2, 3, 1] -> [1, 2, 3], [] -> [], [5, 5, 5] -> [5].
    The original list is not modified.
    """
    seen: set[int] = set()
    unique: list[int] = []

    for number in numbers:
        if number not in seen:
            seen.add(number)
            unique.append(number)

    return unique


if __name__ == "__main__":
    test_cases: list[tuple[list[int], list[int]]] = [
        ([1, 2, 2, 3, 1], [1, 2, 3]),
        ([], []),
        ([5, 5, 5], [5]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 1, 3, 2, 1], [3, 1, 2]),
        ([-1, 0, -1, 0, 1], [-1, 0, 1]),
        ([10], [10]),
        ([2, 2, 1, 1, 3, 3], [2, 1, 3]),
    ]
    for given, expected in test_cases:
        result = remove_duplicates(given)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}: remove_duplicates({given!r}) = {result!r} (expected {expected!r})")
        assert result == expected
    print("All tests passed.")
