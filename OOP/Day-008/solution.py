"""Day 008 — Model a Book with a Class (OOP: classes and objects).

A class is a blueprint; an object is one concrete thing built from it.
Here the blueprint is `Book`, and each book we create is an object with
its own title, author, and page count.
"""


class Book:
    """A simple book with a title, an author, and a page count."""

    def __init__(self, title: str, author: str, pages: int) -> None:
        # __init__ runs automatically when a Book object is created.
        # `self` is the new object; storing values on self gives every
        # object its own copy of the data (instance variables).
        self.title = title
        self.author = author
        self.pages = pages

    def describe(self) -> str:
        """Return a one-line description of this book."""
        return f"'{self.title}' by {self.author} ({self.pages} pages)"

    def is_long(self, threshold: int = 300) -> bool:
        """Return True if the book has more than `threshold` pages."""
        return self.pages > threshold


if __name__ == "__main__":
    tests_passed = 0
    tests_total = 0

    def check(label: str, actual, expected) -> None:
        global tests_passed, tests_total
        tests_total += 1
        if actual == expected:
            tests_passed += 1
            print(f"PASS: {label} = {actual!r} (expected {expected!r})")
        else:
            print(f"FAIL: {label} = {actual!r} (expected {expected!r})")

    clean_code = Book("Clean Code", "Robert C. Martin", 464)
    atomic_habits = Book("Atomic Habits", "James Clear", 320)
    short_stories = Book("Short Stories", "Various Authors", 120)

    # Each object keeps its own instance variables.
    check("clean_code.title", clean_code.title, "Clean Code")
    check("atomic_habits.author", atomic_habits.author, "James Clear")
    check("short_stories.pages", short_stories.pages, 120)

    # Methods read the data stored on `self`.
    check(
        "clean_code.describe()",
        clean_code.describe(),
        "'Clean Code' by Robert C. Martin (464 pages)",
    )
    check(
        "atomic_habits.describe()",
        atomic_habits.describe(),
        "'Atomic Habits' by James Clear (320 pages)",
    )

    # Default threshold is 300 pages.
    check("clean_code.is_long()", clean_code.is_long(), True)
    check("short_stories.is_long()", short_stories.is_long(), False)

    # A custom threshold can be passed in.
    check("atomic_habits.is_long(400)", atomic_habits.is_long(400), False)
    check("atomic_habits.is_long(100)", atomic_habits.is_long(100), True)

    # Changing one object does not affect another object.
    short_stories.pages = 500
    check("short_stories.pages after update", short_stories.pages, 500)
    check("clean_code.pages unchanged", clean_code.pages, 464)

    print(f"\n{tests_passed}/{tests_total} tests passed.")
    assert tests_passed == tests_total, "Some tests failed!"
    print("All tests passed.")
