"""Day 001: Reverse a String (Python Basics, Easy).

Reverse a string without using slicing, to practise loops and string
building -- a classic warm-up in ASE interviews.
"""


def reverse_string(text: str) -> str:
    """Return `text` reversed, built character by character."""
    reversed_chars: list[str] = []
    for index in range(len(text) - 1, -1, -1):
        reversed_chars.append(text[index])
    return "".join(reversed_chars)


if __name__ == "__main__":
    test_cases = [
        ("hello", "olleh"),
        ("Python", "nohtyP"),
        ("a", "a"),
        ("", ""),
        ("racecar", "racecar"),
    ]
    for given, expected in test_cases:
        result = reverse_string(given)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}: reverse_string({given!r}) = {result!r} (expected {expected!r})")
        assert result == expected
    print("All tests passed.")
