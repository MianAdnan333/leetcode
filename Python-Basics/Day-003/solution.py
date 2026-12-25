"""Day 003: Find the First Non-Repeating Character (Python Basics, Easy).

Count how often each character appears with a dictionary, then scan the
string again in order and return the first character counted only once.
Dictionaries are the workhorse of Python backend code, so this pattern
shows up constantly in ASE interviews.
"""


def first_non_repeating(text: str) -> str | None:
    """Return the first character that appears exactly once, or None.

    Examples: "aabbcde" -> "c", "aabb" -> None, "" -> None.
    Comparison is case-sensitive: "aA" -> "a".
    """
    counts: dict[str, int] = {}
    for character in text:
        counts[character] = counts.get(character, 0) + 1

    for character in text:
        if counts[character] == 1:
            return character

    return None


if __name__ == "__main__":
    test_cases: list[tuple[str, str | None]] = [
        ("aabbcde", "c"),
        ("leetcode", "l"),
        ("aabb", None),
        ("", None),
        ("z", "z"),
        ("aA", "a"),
        ("swiss", "w"),
        ("1122334", "4"),
    ]
    for given, expected in test_cases:
        result = first_non_repeating(given)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}: first_non_repeating({given!r}) = {result!r} (expected {expected!r})")
        assert result == expected
    print("All tests passed.")
