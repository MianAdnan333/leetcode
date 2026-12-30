"""Day 006: Safely Parse an Integer (Python Basics, Easy).

User input always arrives as text: a web form field, a query
parameter, or a line typed at a prompt is a string, even when the
user means a number. Backend code must convert that text to an int
without crashing when the user types something that is not a whole
number. This problem practises exception handling: try the
conversion, and return None instead of raising when it fails.
"""


def parse_integer(value: str) -> int | None:
    """Return the integer written in ``value``, or None if invalid.

    Surrounding whitespace is ignored, and a leading ``+`` or ``-``
    sign is allowed: ``" 42 "`` -> 42, ``"-7"`` -> -7. Anything that
    is not a whole number returns None instead of raising:
    ``"3.5"`` -> None, ``"abc"`` -> None, ``""`` -> None. A non-string
    input such as None also returns None.
    """
    try:
        return int(value.strip())
    except (ValueError, AttributeError):
        # ValueError: the text is not a whole number ("abc", "3.5", "").
        # AttributeError: value has no .strip(), e.g. it is None.
        return None


if __name__ == "__main__":
    test_cases: list[tuple[object, int | None]] = [
        ("42", 42),
        ("  -7  ", -7),
        ("+8", 8),
        ("007", 7),
        ("0", 0),
        ("3.5", None),
        ("abc", None),
        ("", None),
        ("   ", None),
        (None, None),
    ]
    for given, expected in test_cases:
        result = parse_integer(given)  # type: ignore[arg-type]
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}: parse_integer({given!r}) = {result!r} (expected {expected!r})")
        assert result == expected
    print("All tests passed.")
