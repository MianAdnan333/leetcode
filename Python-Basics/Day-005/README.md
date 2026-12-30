# Day 005 — Squares of Even Numbers

**Topic:** Python Basics (list comprehensions, filtering, modulo) ·
**Difficulty:** Easy

## Problem statement

Write a function `even_squares(numbers)` that returns a **new** list
containing the square of each even number in `numbers`, in the order
the even numbers appear. Odd numbers are skipped. The original list
must not be modified.

## Example

```text
Input:  [1, 2, 3, 4]
Output: [4, 16]

Input:  [-4, -3, -2, -1]
Output: [16, 4]
```

## Approach

This problem is a **filter + transform**: keep some items, change each
kept item, collect the results in a new list. A **list comprehension**
expresses exactly that in one line:

```python
[number * number for number in numbers if number % 2 == 0]
```

Read it left to right in three parts:

1. `number * number` — what goes into the new list (the transform).
2. `for number in numbers` — where items come from (the loop).
3. `if number % 2 == 0` — which items are kept (the filter). `%` is
   the remainder operator: an even number leaves remainder `0` when
   divided by 2, an odd number leaves `1`.

**Dry run** for `[1, 2, 3, 4]`:

| `number` | `number % 2` | Kept? | Appended | Result so far |
|----------|--------------|-------|----------|---------------|
| 1 | 1 | No | — | `[]` |
| 2 | 0 | Yes | `2 * 2 = 4` | `[4]` |
| 3 | 1 | No | — | `[4]` |
| 4 | 0 | Yes | `4 * 4 = 16` | `[4, 16]` |

The equivalent plain loop makes the same steps explicit:

```python
result = []
for number in numbers:
    if number % 2 == 0:
        result.append(number * number)
```

Why prefer the comprehension here? It states the intent — "a new list
of squares of the evens" — in one expression, with no temporary empty
list or `append` bookkeeping to get wrong. It is also the pattern you
will write constantly in backend code, e.g.
`[user.id for user in users if user.is_active]`. The rule of thumb:
use a comprehension when it fits on one readable line; switch back to
a loop when the logic needs several statements, because readability
beats cleverness.

Edge cases: an empty list gives `[]`; a list with no evens gives
`[]`; `0` is even (`0 % 2 == 0`) so it is kept and squares to `0`;
negative evens work because Python's `%` returns `0` for them too
(`-4 % 2 == 0`).

Important Python syntax:

- `[expr for x in iterable if condition]` — the comprehension shape:
  expression, loop, optional filter, all inside square brackets.
- `number % 2 == 0` — the standard evenness test. (`number & 1 == 0`
  also works but is less beginner-readable.)
- A comprehension always builds a **new** list; the input is untouched.

## Implementation

```python
def even_squares(numbers: list[int]) -> list[int]:
    """Return the squares of the even numbers, in original order."""
    return [number * number for number in numbers if number % 2 == 0]
```

## Complexity

- **Time:** O(n) — each number is visited once; the modulo test and
  the multiplication are O(1).
- **Space:** O(k) — the result holds one entry per even number, where
  `k` is at most `n`. No extra working storage beyond the result.

## Concepts learned

- List comprehension syntax: `[transform for item in iterable if filter]`.
- The filter + transform pattern, and its plain-loop equivalent.
- The modulo operator `%` for even/odd tests, including `0` and
  negatives.
- When a comprehension helps readability and when a loop is clearer.
- Edge cases: empty list, no evens, zero, negative numbers.

## Interview follow-up

How would you change this to a **generator expression**
(`(number * number for number in numbers if number % 2 == 0)`) — what
do you gain in memory, and what do you lose compared with a list?
