# Day 007 — Count Lines and Words in a Text File

**Topic:** Python Basics (file handling, `with`, strings) ·
**Difficulty:** Easy

## Problem statement

Write a function `analyse_text_file(file_path)` that opens a text
file and returns a dictionary with three counts:

- `"lines"` — how many lines the file has,
- `"words"` — how many whitespace-separated words it contains,
- `"characters"` — how many characters it contains, including
  spaces and newline characters.

An empty file returns three zeros. If the file does not exist, let
Python's `FileNotFoundError` reach the caller instead of hiding it.

This is everyday backend work: log files, uploaded documents, and
CSV exports all start with opening a file and reading it safely —
without loading a potentially huge file into memory at once, and
without forgetting to close it afterwards.

## Example

```text
File content:
hello world
python is fun

Output: {"lines": 2, "words": 5, "characters": 26}
```

(The character count includes the newline at the end of each line:
`"hello world\n"` is 12 characters and `"python is fun\n"` is 14.)

## Approach

Three ideas do all the work:

1. **`with open(...) as text_file:`** — the `with` statement is a
   *context manager*. It opens the file when the block starts and
   closes it automatically when the block ends — even if an error
   happens inside. Forgetting to close files leaks operating-system
   resources and can lock files on some systems, so `with` is the
   standard, safe way to handle files in Python.
2. **Iterate line by line.** `for line in text_file:` yields one
   line at a time. The alternative, `text_file.read()`, loads the
   whole file into memory — fine for a small file, dangerous for a
   2 GB log file. Line-by-line keeps memory roughly the size of the
   longest single line.
3. **`line.split()` counts words.** With no argument, `split()`
   breaks on any run of whitespace (spaces, tabs, newlines) and
   ignores leading/trailing whitespace, so `"  hello   world "`
   gives `["hello", "world"]` — exactly 2 words, no phantom empty
   strings from the extra spaces.

**Dry run** on the example file:

| Line read | `len(line)` | `line.split()` | Running totals |
|-----------|-------------|----------------|----------------|
| `"hello world\n"` | 12 | `["hello", "world"]` | lines 1, words 2, chars 12 |
| `"python is fun\n"` | 14 | `["python", "is", "fun"]` | lines 2, words 5, chars 26 |

Why not catch `FileNotFoundError` and return zeros (like Day 006
returned `None` for bad input)? Because the two situations differ.
In Day 006, invalid user text is *expected* and the caller can
reasonably continue. A missing file usually means a wrong path or a
deployment problem — silently reporting "0 lines" would hide that
bug and make it much harder to find. Letting the exception propagate
fails loudly, where the caller can log it or show a proper error.

Edge cases: an empty file yields no lines at all, so all counts stay
0; a blank line (`"\n"`) counts as a line with 0 words; a last line
without a trailing newline still counts as a line; tabs separate
words just like spaces.

Important Python syntax:

- `with open(path, encoding="utf-8") as f:` — open safely, always
  close; always name the encoding instead of relying on the system
  default.
- `for line in text_file:` — stream a file one line at a time.
- `line.split()` — split on any whitespace, dropping empties.
- `dict[str, int]` — a type hint for a dict with string keys and
  integer values.

## Implementation

```python
from pathlib import Path


def analyse_text_file(file_path: str | Path) -> dict[str, int]:
    """Return the line, word, and character counts of a text file."""
    lines = 0
    words = 0
    characters = 0

    with open(file_path, encoding="utf-8") as text_file:
        for line in text_file:
            lines += 1
            characters += len(line)
            words += len(line.split())

    return {"lines": lines, "words": words, "characters": characters}
```

## Complexity

- **Time:** O(n) — every character is examined once, where `n` is
  the size of the file.
- **Space:** O(L) — only one line is held in memory at a time,
  where `L` is the length of the longest line (plus its word list).
  This is the key advantage over `read()`, which needs O(n).

## Concepts learned

- `with open(...)` — context managers that always close the file.
- Streaming a file line by line instead of loading it all at once.
- `str.split()` with no argument for whitespace word counting.
- Specifying `encoding="utf-8"` explicitly when opening text files.
- Deciding when *not* to catch an exception: missing files should
  fail loudly (contrast with Day 006's `None` for bad user input).
- Testing file code with `tempfile` and `pathlib.Path`.

## Interview follow-up

Your function streams line by line, but a single line could itself
be gigabytes long (for example, a minified JSON file with no
newlines). How would you count words in fixed-size chunks instead —
and what extra care does a word split across two chunk boundaries
need?
