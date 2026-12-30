"""Day 007: Count Lines and Words in a Text File (Python Basics, Easy).

Backend code reads files constantly: log files, uploaded documents,
CSV exports, and configuration. This problem practises file handling
the safe way -- opening a file with ``with`` so Python closes it for
you, and reading it one line at a time so a huge file never has to
fit in memory all at once.
"""

from pathlib import Path


def analyse_text_file(file_path: str | Path) -> dict[str, int]:
    """Return the line, word, and character counts of a text file.

    The result is a dictionary with three keys: ``"lines"`` (number
    of lines), ``"words"`` (number of whitespace-separated words),
    and ``"characters"`` (number of characters, including spaces
    and newline characters). An empty file gives three zeros.

    Raises:
        FileNotFoundError: If no file exists at ``file_path``. This
            is deliberately *not* caught here: a missing file is a
            problem the caller should know about, not silently
            treat as an empty file.
    """
    lines = 0
    words = 0
    characters = 0

    # ``with`` closes the file automatically when the block ends,
    # even if an error occurs inside it. Iterating over the file
    # yields one line at a time, so memory stays small.
    with open(file_path, encoding="utf-8") as text_file:
        for line in text_file:
            lines += 1
            characters += len(line)
            # split() with no argument splits on any run of
            # whitespace and ignores leading/trailing spaces,
            # so "  hello   world " gives ["hello", "world"].
            words += len(line.split())

    return {"lines": lines, "words": words, "characters": characters}


if __name__ == "__main__":
    import tempfile

    # Each test writes its content to a real temporary file, runs
    # the function on it, and compares the counts. TemporaryDirectory
    # deletes the folder (and the files in it) when the block ends.
    test_cases: list[tuple[str, dict[str, int]]] = [
        # content, expected counts
        ("", {"lines": 0, "words": 0, "characters": 0}),
        ("hello", {"lines": 1, "words": 1, "characters": 5}),
        ("hello world\n", {"lines": 1, "words": 2, "characters": 12}),
        (
            "hello world\npython is fun\n",
            {"lines": 2, "words": 5, "characters": 26},
        ),
        # Extra spaces must not create phantom words.
        ("  spaced   out  \n", {"lines": 1, "words": 2, "characters": 17}),
        # A blank line still counts as a line, with zero words.
        ("first\n\nthird\n", {"lines": 3, "words": 2, "characters": 13}),
        # No trailing newline on the last line: it still counts.
        ("one\ntwo", {"lines": 2, "words": 2, "characters": 7}),
        # Tabs separate words just like spaces do.
        ("a\tb\tc\n", {"lines": 1, "words": 3, "characters": 6}),
    ]

    with tempfile.TemporaryDirectory() as temp_dir:
        for index, (content, expected) in enumerate(test_cases):
            test_path = Path(temp_dir) / f"test_{index}.txt"
            test_path.write_text(content, encoding="utf-8")
            result = analyse_text_file(test_path)
            status = "PASS" if result == expected else "FAIL"
            print(
                f"{status}: analyse_text_file({content!r}) = {result} "
                f"(expected {expected})"
            )
            assert result == expected

        # A missing file must raise FileNotFoundError, not return zeros.
        try:
            analyse_text_file(Path(temp_dir) / "does_not_exist.txt")
        except FileNotFoundError:
            print("PASS: missing file raises FileNotFoundError")
        else:
            raise AssertionError("missing file should raise FileNotFoundError")

    print("All tests passed.")
