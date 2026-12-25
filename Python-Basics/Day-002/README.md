# Day 002 — Find the Second Largest Number

**Topic:** Python Basics (lists, loops, conditionals) · **Difficulty:** Easy

## Problem statement

Write a function `second_largest(numbers)` that returns the
second-largest **distinct** value in a list of integers. If there is no
second distinct value (empty list, one element, or all elements equal),
return `None`. Do not sort the list — solve it in a single pass.

## Example

```text
Input:  [10, 5, 8, 20]
Output: 10

Input:  [7, 7, 7]
Output: None
```

## Approach

Keep two variables while scanning the list once:

- `largest` — the biggest value seen so far.
- `second` — the biggest value seen so far that is smaller than `largest`.

For each `number`:

1. If it beats `largest`, the old `largest` becomes the new `second`,
   and `number` becomes `largest`.
2. Otherwise, if it is not equal to `largest` and beats `second`,
   it becomes the new `second`.
3. Otherwise, ignore it.

**Dry run** for `[10, 5, 8, 20]`:

| number | largest | second | why |
|--------|---------|--------|-----|
| 10 | 10 | None | first value becomes largest |
| 5 | 10 | 5 | smaller than largest, beats empty second |
| 8 | 10 | 8 | smaller than largest, beats 5 |
| 20 | 20 | 10 | new largest; old largest (10) becomes second |

Result: `10`. ✅

Why not `sorted(numbers)[-2]`? Sorting costs O(n log n), and it breaks
with duplicates (`[7, 7, 7]` would wrongly return `7`). One pass with
two variables is O(n) and handles duplicates by checking
`number != largest`.

Important Python syntax:

- `None` is Python's "no value yet" marker — perfect for "not found".
- `int | None` is a type hint meaning "an int or None".
- `elif` only runs when the first `if` was false, so a new largest is
  never also compared against `second` in the same step.

## Implementation

```python
def second_largest(numbers: list[int]) -> int | None:
    """Return the second-largest distinct value, or None if none exists."""
    largest: int | None = None
    second: int | None = None

    for number in numbers:
        if largest is None or number > largest:
            second = largest
            largest = number
        elif number != largest and (second is None or number > second):
            second = number

    return second
```

## Complexity

- **Time:** O(n) — each element is visited once.
- **Space:** O(1) — only two variables, however long the list is.

## Concepts learned

- Tracking "best so far" values with variables inside a loop.
- Using `None` as a sentinel for "nothing found yet".
- `if` / `elif` chains and compound conditions with `and` / `or`.
- Handling duplicates and edge cases (empty, single, all-equal lists).
- Why a single pass beats sorting when you only need the top two.

## Interview follow-up

How would you find the **k-th** largest distinct value in a list, and
what data structure would you use when k is small but the list is huge?
