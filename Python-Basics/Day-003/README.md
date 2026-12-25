# Day 003 — Find the First Non-Repeating Character

**Topic:** Python Basics (dictionaries, strings, loops) · **Difficulty:** Easy

## Problem statement

Write a function `first_non_repeating(text)` that returns the first
character in `text` that appears **exactly once**. If every character
repeats (or the string is empty), return `None`. Comparison is
case-sensitive, so `"a"` and `"A"` are different characters.

## Example

```text
Input:  "aabbcde"
Output: "c"

Input:  "aabb"
Output: None
```

## Approach

Two passes over the string, with a dictionary as the memory between them:

1. **Count:** walk through the string once and record, for each
   character, how many times it appears: `counts[character] += 1`
   (starting from 0 the first time we see it).
2. **Scan in order:** walk through the string again from the start.
   The first character whose count is exactly `1` is the answer,
   because we are checking characters in their original order.
3. If no character has count `1`, return `None`.

**Dry run** for `"aabbcde"`:

| Step | What happens |
|------|--------------|
| Count pass | `counts` becomes `{"a": 2, "b": 2, "c": 1, "d": 1, "e": 1}` |
| Scan `a` | count is 2 → skip |
| Scan next `a` | count is 2 → skip |
| Scan `b`, `b` | count is 2 → skip both |
| Scan `c` | count is 1 → return `"c"` ✅ |

Why a dictionary? Looking a character up in a dict is O(1) on average,
so counting is fast no matter how long the string is. The beginner
alternative — for each character, scan the whole string to count it —
costs O(n²) and gets slow quickly. "Count with a dict, then scan" is
one of the most reusable patterns in Python interviews.

Important Python syntax:

- `counts.get(character, 0)` returns the current count, or `0` if the
  character is not in the dict yet — so we never crash with a `KeyError`
  on a first sighting.
- `dict[str, int]` is a type hint: keys are strings, values are ints.
- Dictionaries remember insertion order, but here we deliberately scan
  the original string for the second pass, which makes the "first"
  part obvious and correct.

## Implementation

```python
def first_non_repeating(text: str) -> str | None:
    """Return the first character that appears exactly once, or None."""
    counts: dict[str, int] = {}
    for character in text:
        counts[character] = counts.get(character, 0) + 1

    for character in text:
        if counts[character] == 1:
            return character

    return None
```

## Complexity

- **Time:** O(n) — two single passes over the string; dict lookups are
  O(1) on average.
- **Space:** O(k) — one dict entry per distinct character, where `k`
  is at most the alphabet size and never more than `n`.

## Concepts learned

- Counting frequencies with a dictionary — the classic "hash map" pattern.
- `dict.get(key, default)` to handle a missing key without `KeyError`.
- Why two O(n) passes beat one O(n²) nested loop.
- Returning early as soon as the answer is found.
- Edge cases: empty string, all characters repeating, case sensitivity.

## Interview follow-up

How would you solve this if characters arrive one at a time in a stream
and you must report the first non-repeating character after each new
character, without rescanning everything?
