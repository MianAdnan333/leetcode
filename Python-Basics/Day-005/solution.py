"""Day 005: Squares of Even Numbers (Python Basics, Easy).

Filter a list down to its even numbers and square each one, in a
single list comprehension. A comprehension says "build a new list by
transforming the items that pass a condition" in one readable line —
the same pattern backend code uses to extract IDs, names, or prices
from a list of records. The original list is not modified.
"""


def even_squares(numbers: list[int]) -> list[int]:
    """Return the squares of the even numbers, in original order.

    Examples: [1, 2, 3, 4] -> [4, 16], [] -> [], [1, 3, 5] -> [].
    Zero counts as even (0 % 2 == 0), and negative evens work too
    because -4 % 2 == 0 in Python.
    """
    return [number * number for number in numbers if number % 2 == 0]


if __name__ == "__main__":
    test_cases: list[tuple[list[int], list[int]]] = [
        ([1, 2, 3, 4], [4, 16]),
        ([], []),
        ([1, 3, 5], []),
        ([2, 4, 6], [4, 16, 36]),
        ([0, 1, 2], [0, 4]),
        ([-4, -3, -2, -1], [16, 4]),
        ([10], [100]),
        ([7, 8, 9, 10, 11, 12], [64, 100, 144]),
    ]
    for given, expected in test_cases:
        result = even_squares(given)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}: even_squares({given!r}) = {result!r} (expected {expected!r})")
        assert result == expected
    print("All tests passed.")
