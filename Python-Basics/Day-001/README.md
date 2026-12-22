# Day 001 — Reverse a String

**Topic:** Python Basics · **Difficulty:** Easy

## Problem statement

Write a function `reverse_string(text)` that returns the given string
reversed, without using Python's slicing shortcut (`text[::-1]`).
Practising the manual loop builds the fundamentals interviewers test.

## Example

```text
Input:  "hello"
Output: "olleh"

Input:  "Python"
Output: "nohtyP"
```

## Approach

Strings in Python are immutable, so we cannot swap characters in place.
Instead:

1. Walk through the string from the last index down to `0` using
   `range(len(text) - 1, -1, -1)`.
2. Append each character to a list.
3. Join the list into one string with `"".join(...)`.

**Dry run** for `"abc"`: indices `2, 1, 0` give `c`, then `b`, then `a`,
so the list is `["c", "b", "a"]` and the joined result is `"cba"`.

Why a list instead of `result += char`? Repeated string concatenation
copies the whole string each time, which can become O(n²). Appending to a
list is O(1) per character, and one final `join` is O(n).

## Implementation

```python
def reverse_string(text: str) -> str:
    """Return `text` reversed, built character by character."""
    reversed_chars: list[str] = []
    for index in range(len(text) - 1, -1, -1):
        reversed_chars.append(text[index])
    return "".join(reversed_chars)
```

## Complexity

- **Time:** O(n) — each character is visited once.
- **Space:** O(n) — the list and the new string each hold n characters.

## Concepts learned

- Strings are immutable in Python.
- `range(start, stop, step)` with a negative step walks backwards.
- Building strings with a list + `"".join(...)` is faster than `+=`.
- Type hints (`text: str -> str`) make intent clear.
- Edge cases: empty string and single character work naturally.

## Interview follow-up

How would you reverse the *words* in a sentence (e.g. `"I love Python"`
→ `"Python love I"`) while keeping each word's spelling intact?
