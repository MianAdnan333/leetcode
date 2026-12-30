# Day 006 — Safely Parse an Integer

**Topic:** Python Basics (exception handling, `try`/`except`, strings) ·
**Difficulty:** Easy

## Problem statement

Write a function `parse_integer(value)` that converts a string to an
integer. Surrounding whitespace is ignored and a leading `+` or `-`
sign is allowed. If the string does not contain a valid whole
number, return `None` instead of raising an exception. A non-string
input such as `None` must also return `None`.

This is a real backend task: form fields, query parameters, and
command-line input all arrive as strings, and your code must survive
a user typing `abc` where a number belongs.

## Example

```text
Input:  " 42 "
Output: 42

Input:  "-7"
Output: -7

Input:  "3.5"
Output: None

Input:  "abc"
Output: None
```

## Approach

Python's built-in `int()` already knows how to parse a whole number
from text — including a sign and leading zeros (`int("007")` is `7`).
The only problem is what it does with bad input: `int("abc")` raises
a `ValueError`, and an unhandled exception crashes the program (or,
in a web app, returns a 500 error to the user).

**Exception handling** lets us say: "try this, and if it fails in a
way I expect, do this instead."

```python
try:
    return int(value.strip())
except (ValueError, AttributeError):
    return None
```

Read it in three parts:

1. `try:` — run the risky line. `.strip()` removes surrounding
   whitespace first, so `" 42 "` becomes `"42"`.
2. `except (ValueError, AttributeError):` — if the risky line raises
   either of these, jump here instead of crashing. `ValueError`
   means the text is not a whole number (`"abc"`, `"3.5"`, `""`).
   `AttributeError` means `value` has no `.strip()` method — for
   example, it is `None`.
3. `return None` — `None` is the "no valid number" signal the caller
   can check with `if result is None:`.

**Dry run** for a few inputs:

| Input | `value.strip()` | `int(...)` | Result |
|-------|-----------------|------------|--------|
| `" 42 "` | `"42"` | `42` | `42` |
| `"-7"` | `"-7"` | `-7` | `-7` |
| `"3.5"` | `"3.5"` | raises `ValueError` | `None` |
| `""` | `""` | raises `ValueError` | `None` |
| `None` | raises `AttributeError` | — | `None` |

Why catch specific exceptions instead of a bare `except:`? A bare
`except:` also swallows bugs you did not expect — a typo in your own
code would silently return `None` and hide the real problem. Naming
the exceptions you expect documents exactly which failures are
"normal bad input" and lets everything else crash loudly during
development, where you can see and fix it.

Edge cases: an empty or whitespace-only string is invalid (`None`);
`"3.5"` is invalid because it is not a *whole* number, even though
it is numeric; `"007"` is valid and parses to `7`.

Important Python syntax:

- `try:` / `except SomeError:` — run code, handle a named failure.
- `except (ValueError, AttributeError):` — a tuple catches several
  exception types in one handler.
- `value.strip()` — removes leading/trailing whitespace from a string.
- `int | None` — a type hint meaning "an int, or None".

## Implementation

```python
def parse_integer(value: str) -> int | None:
    """Return the integer written in value, or None if invalid."""
    try:
        return int(value.strip())
    except (ValueError, AttributeError):
        return None
```

## Complexity

- **Time:** O(n) — `strip()` and `int()` each scan the string once,
  where `n` is its length.
- **Space:** O(n) — `strip()` builds a new string no longer than the
  input. The returned integer itself is small and fixed-size for
  ordinary inputs.

## Concepts learned

- `try`/`except` for handling expected failures without crashing.
- `ValueError` from `int()` on non-numeric text.
- Catching several exception types with a tuple, and why specific
  exceptions beat a bare `except:`.
- Returning `None` as a "no valid value" signal callers can check.
- `str.strip()` for cleaning user input before parsing it.

## Interview follow-up

In a web API, would you rather return `None` for invalid input or
raise a custom exception (for example `InvalidInputError`) that the
framework turns into a 400 response — and what are the trade-offs of
each choice for the code that calls this function?
