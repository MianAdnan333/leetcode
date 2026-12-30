# Day 004 — Remove Duplicates from a List

**Topic:** Python Basics (sets, lists, loops) · **Difficulty:** Easy

## Problem statement

Write a function `remove_duplicates(numbers)` that returns a **new**
list containing each value from `numbers` only once, keeping the order
in which values first appear. The original list must not be modified.

## Example

```text
Input:  [1, 2, 2, 3, 1]
Output: [1, 2, 3]

Input:  [3, 1, 3, 2, 1]
Output: [3, 1, 2]
```

## Approach

Use a **set** as the memory of what we have already kept:

1. Start with an empty set `seen` and an empty list `unique`.
2. Walk through the input once. For each `number`:
   - If `number not in seen`, it is new: add it to `seen` and append
     it to `unique`.
   - Otherwise it is a duplicate: skip it.
3. Return `unique`.

**Dry run** for `[3, 1, 3, 2, 1]`:

| Step | `number` | In `seen`? | Action | `unique` after |
|------|----------|------------|--------|----------------|
| 1 | 3 | No | keep | `[3]` |
| 2 | 1 | No | keep | `[3, 1]` |
| 3 | 3 | Yes | skip | `[3, 1]` |
| 4 | 2 | No | keep | `[3, 1, 2]` |
| 5 | 1 | Yes | skip | `[3, 1, 2]` |

Why a set and not just checking `if number not in unique`? Checking
membership in a **list** scans the whole list, so the beginner version
costs O(n²). A **set** is a hash table (like yesterday's dictionary,
but storing only keys), so `number in seen` is O(1) on average no
matter how many values it holds. One pass with a set is O(n).

Why not just `list(set(numbers))`? That removes duplicates, but a set
does not promise to keep the original order, so the result can come
back shuffled. Keeping a separate result list is what preserves the
first-appearance order — exactly what real backend code usually wants
(unique user IDs, tags, or email addresses in the order received).

Important Python syntax:

- `seen: set[int] = set()` — an empty set. Note `{}` would create an
  empty **dictionary**, not a set.
- `number not in seen` — the membership test; `in` / `not in` work on
  sets, lists, dicts, and strings, but only sets and dicts are O(1).
- `seen.add(number)` adds one value to a set (lists use `.append()`).

## Implementation

```python
def remove_duplicates(numbers: list[int]) -> list[int]:
    """Return a new list with duplicates removed, order preserved."""
    seen: set[int] = set()
    unique: list[int] = []

    for number in numbers:
        if number not in seen:
            seen.add(number)
            unique.append(number)

    return unique
```

## Complexity

- **Time:** O(n) — one pass over the list; set membership and `add`
  are O(1) on average.
- **Space:** O(k) — the set and result list each hold one entry per
  distinct value, where `k` is at most `n`.

## Concepts learned

- Sets as hash tables: O(1) average membership checks with `in`.
- The "seen set" pattern for deduplication while preserving order.
- Why `list(set(...))` loses ordering, and why `if x not in list`
  inside a loop quietly becomes O(n²).
- `set()` vs `{}` (empty set vs empty dictionary).
- Edge cases: empty list, all values equal, negatives and zero.

## Interview follow-up

How would you remove duplicates if the list were already sorted, using
only O(1) extra space — and what would you give up compared with the
set approach?
