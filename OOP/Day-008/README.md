# Day 008 — Model a Book with a Class

**Topic:** OOP — classes and objects, `__init__`, instance variables, instance methods
**Difficulty:** Easy

## Problem statement

Phase 1 (Python basics) is done, so today Phase 2 begins: Object-Oriented
Programming. Instead of loose variables and separate functions, we bundle
related data and behaviour together into a **class**.

Write a `Book` class that:

1. Stores a `title` (string), an `author` (string), and a `pages` count
   (integer) when a book object is created.
2. Has a `describe()` method that returns a one-line description.
3. Has an `is_long(threshold=300)` method that returns `True` when the book
   has more than `threshold` pages.

Each book object must keep its own data: creating or changing one book must
never affect another.

## Example input / output

```python
book = Book("Clean Code", "Robert C. Martin", 464)
book.describe()   # "'Clean Code' by Robert C. Martin (464 pages)"
book.is_long()    # True  (464 > 300)
book.is_long(500) # False (464 is not > 500)
```

## Approach

Think of a class as a **blueprint** and an object as one real thing built
from that blueprint. `Book` is the blueprint; `Book("Clean Code", ...)`
builds one actual book object.

- `class Book:` starts the blueprint. By convention class names use
  `PascalCase`.
- `__init__` is a special method Python calls automatically the moment an
  object is created. Its job is to set up the object's starting data.
- `self` refers to the specific object being created or used. When we write
  `self.title = title`, we store the value **on that object**, so every book
  carries its own title. These are called **instance variables**.
- `describe()` and `is_long()` are **instance methods**: normal functions
  defined inside the class whose first parameter is `self`, which lets them
  read the object's own data (`self.pages`, etc.).
- `threshold: int = 300` is a default argument: callers may omit it, or pass
  their own value.

### Dry run

```text
clean_code = Book("Clean Code", "Robert C. Martin", 464)
  -> Python creates an empty object, then calls
     __init__(self=<new object>, title="Clean Code",
              author="Robert C. Martin", pages=464)
  -> self.title / self.author / self.pages are stored on the object.

clean_code.is_long()
  -> is_long(self=clean_code, threshold=300)
  -> self.pages is 464, and 464 > 300, so it returns True.
```

Note that you never pass `self` yourself — Python fills it in automatically
when you call a method on an object with dot notation.

## Implementation

See [`solution.py`](solution.py). It defines the `Book` class and runs 11
test cases under `if __name__ == "__main__":`, covering attribute access,
`describe()`, `is_long()` with default and custom thresholds, and proof that
two objects hold independent data.

## Complexity

- **Time:** O(1) for creating an object and for each method call — they only
  store or read a fixed number of values.
- **Space:** O(1) per book object (three stored values).

## Concepts learned

- A class is a blueprint; an object (instance) is built from it.
- `__init__` runs automatically on creation and sets up instance variables.
- `self` is the current object; `self.x` stores data per object, so objects
  are independent of each other.
- Instance methods take `self` first and access the object's data through it.
- Default argument values (`threshold=300`) make methods flexible.
- This is the foundation of backend code: models like `User`, `Order`, or
  `Product` in Django/FastAPI are classes exactly like `Book`, just bigger.

## Interview follow-up

What is the difference between a class variable and an instance variable,
and what happens if you define `pages = 0` directly in the class body instead
of inside `__init__`? (Hint: think about which data is shared by all books
versus owned by one book — that is tomorrow's topic.)
