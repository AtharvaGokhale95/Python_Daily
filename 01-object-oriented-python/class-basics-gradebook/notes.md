# Class Basics: Gradebook

**Topic:** Object-Oriented Python · **Difficulty:** Easy · OOP problem (no LeetCode page) · Roadmap #1

## Problem
Build a class `Gradebook` that keeps the scores of one course: `Gradebook(course, pass_mark=50)`, `add_score(student_name, score)`, `average`, `passed`, `students()`, `len(book)`, `repr(book)`, `str(book)`, a `@staticmethod` `letter_grade(score)` and a `@classmethod` `from_dict(course, score_by_student, pass_mark=50)`.

Example: `book = Gradebook("Math", pass_mark=60)`, scores Asha 80 and 50, Ben 40 → `book.average("Asha")` is `65.0`, `book.passed("Asha")` is `True`, `book.passed("Ben")` is `False`, `book.students()` is `["Asha", "Ben"]`, `len(book)` is `2`, `str(book)` is `"Math: 2 students"`.

Rules: `course` and student names must be non-empty strings (`TypeError` / `ValueError`); scores and `pass_mark` are an `int` or `float` from 0 to 100 and a `bool` is not a number; an unknown student raises `KeyError`; `passed` must call `self.average`; `from_dict` must build the book with `cls(...)` so a subclass gets a subclass back, and a student with an empty list is not added.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | Instance attributes only (Day 26) | add_score, len O(1); average, passed O(m); students O(s log s); from_dict O(total scores) | O(total scores) |
| 2 | Class attributes: shared default and counter (Day 27) | same as approach 1 | same |

m = number of scores of one student, s = number of students.

### 1. Instance attributes only
_Idea:_ Everything is stored on the object: `__init__` checks `course` and `pass_mark` and stores them as `self.course` and `self.pass_mark`, plus an empty dict `self._score_by_student` that maps a student name to the list of that student's scores. Each method reads that dict through `self`, so two books never share data. `add_score` validates first and then appends; `average` is `sum / len`; `passed` calls `self.average`; `students()` is `sorted()` of the dict's keys.

**Complexity:** `add_score`, `len` and `repr` are O(1); `average` and `passed` add up one student's scores: O(m); `students()` sorts s names: O(s log s); `from_dict` calls `add_score` once per score: O(total scores). The space is the dict of lists: O(total scores). Timing: 200,000 `add_score` calls over 50,000 students took 0.26 s, `students()` on those 50,000 names 3 ms, and `passed` for all of them 0.04 s.

#### Code walkthrough: Approach 1

| Element | What it does |
|---|---|
| `class Gradebook:` | Defines a class: a blueprint. `Gradebook("Math")` builds one object (an instance) from it; the class holds the code once and every object holds its own data. |
| `def __init__(self, course, pass_mark=50)` | The initializer. Python runs it right after it creates the object, so `Gradebook("Math")` calls `__init__` for you. `pass_mark=50` is a default: the caller may leave it out. |
| `self` | The object the method was called on. `book.add_score(...)` means `Gradebook.add_score(book, ...)`; Python fills `self` in. Inside a method, `self.x` is that object's data and `self.other()` calls another method of the same object. |
| `course: str`, `-> None`, `-> list[str]` | Type hints: documentation only, Python does not enforce them. `-> None` says "returns nothing". |
| `self.course = course` | Creates an **attribute** on the object: the parameter `course` disappears when `__init__` ends, the attribute stays as long as the object lives. |
| `self._score_by_student = {}` | An empty dict (`{}`) kept on the object: key = student name, value = list of scores. The leading underscore means "internal, not for callers" (a convention, not enforced). |
| `self._validate_course(course)` | Calls a static helper through `self`. It runs first so a bad call stops before anything is stored. |
| `if student_name not in self._score_by_student:` | `in` tests whether a key exists in a dict (O(1)); `not in` is the opposite. The body creates the empty list the first time a student appears. |
| `self._score_by_student[student_name] = []` | Assigns a new empty list to that key. |
| `self._score_by_student[student_name].append(score)` | Looks up the student's list and adds one score at its end. |
| `raise KeyError(f"unknown student: {student_name!r}")` | Stops the method with a `KeyError`, the error for a missing key. In the f-string, `{...}` is replaced by the value and `!r` uses `repr()`, so a string keeps its quote marks. |
| `sum(scores) / len(scores)` | `sum` adds the numbers in a list, `len` counts them; `/` is true division and always returns a float. |
| `average = self.average(student_name)` | `passed` reuses another method of the same object through `self` instead of repeating the maths; it also gets the `KeyError` for free. |
| `return average >= self.pass_mark` | `>=` gives `True` or `False`, which is returned directly. |
| `sorted(self._score_by_student.keys())` | `.keys()` is a view of the names; `sorted()` builds a NEW list in A to Z order and leaves the dict alone, so every call returns a fresh list. |
| `def __len__(self)` | A **dunder (double underscore) method**: Python calls it for `len(book)`. It returns `len(self._score_by_student)`, the number of students. |
| `def __repr__(self)` | Python calls it for `repr(book)` (developer text). `f"Gradebook({self.course!r}, students={len(self)})"`: `len(self)` runs `__len__` above. |
| `def __str__(self)` | Python calls it for `str(book)` and `print(book)` (friendly text). |
| `"student" if count == 1 else "students"` | A conditional expression: the value before `if` when the test is true, otherwise the value after `else`. |
| `@staticmethod` | The method takes neither `self` nor `cls`: it is a plain function stored in the class. It works through the class (`Gradebook.letter_grade(92)`) and through an object (`book.letter_grade(92)`). |
| `Gradebook._validate_score(score)` | A static method has no `self`, so it reaches the other static helper through the class name. |
| `if score >= 90: ... elif ... return "F"` | The first true branch returns; the final `return "F"` runs for everything below 60. |
| `@classmethod` and `cls` | The first parameter is the class the method was called on, not an object. `Gradebook.from_dict(...)` gets `cls = Gradebook`; on a subclass it gets the subclass. |
| `book = cls(course, pass_mark)` | Builds a new object through `__init__` (so the arguments are validated) using `cls`, not the hard-coded name `Gradebook`, so a subclass gets a subclass back. |
| `for student_name, score_list in score_by_student.items():` | `.items()` gives (key, value) pairs; the loop unpacks each pair into two names. |
| `-> "Gradebook"` | The return type written as a string, because the class is not finished being defined at that point. |
| `isinstance(score, bool) or not isinstance(score, (int, float))` | `isinstance` tests the type; a tuple of types means "either". `bool` is a subclass of `int`, so `True` would pass the `int` test: the `bool` check comes first to reject it. |
| `0 <= score <= 100` | A chained comparison: true only when both parts are true. |
| `course.strip()` | Removes spaces at both ends; an empty result is falsy, so `not course.strip()` catches `""` and `"   "`. |
| `raise TypeError(...)` / `raise ValueError(...)` | `TypeError` is the wrong type, `ValueError` is the right type with a bad value. |
| `if __name__ == "__main__":` | Runs the demo only when the file is run directly, not when a test imports it. |

**Trace for `book.passed("Asha")` with scores `[80, 50]` and `pass_mark = 60`:** `passed(book, "Asha")` runs with `self = book` → `self.average("Asha")` → `_validate_student` accepts the name → `"Asha"` is in the dict → `scores = [80, 50]` → `sum = 130`, `len = 2` → `65.0` → `65.0 >= 60` → `True`.

**Tests:** passes all 81 of Atharva's own tests in `test_class_basics_gradebook.py` for this approach. Claude also ran the test file against 24 deliberately buggy versions of the class (average off by one, `>` instead of `>=`, `passed` redoing the maths, unsorted or non-copy `students()`, `len` counting scores, always-plural `str`, `repr` without `!r`, grade boundaries, `letter_grade` without validation, `from_dict` with the class name hard-coded or without the dict check, a `bool` accepted as a score or pass mark, score 100 rejected, blank course or student accepted, a bad score stored before validation, a dict shared between books, no `KeyError`, empty students added by `from_dict`, wrong default pass mark, and scores overwritten instead of appended): all 24 were caught.

Review notes:
- Correct, readable and thoroughly commented. Validation runs before any change, so a bad call never leaves a half-updated book.
- `passed` calls `self.average` as required; a subclass that overrides `average` changes `passed` too.
- `average` validates the name first, so `average("")` raises `ValueError` rather than `KeyError`; a fair choice that the rules allow.
- `from_dict` uses `cls(...)` and `add_score`, so validation is reused and a subclass gets a subclass back.
- The `if name not in dict: dict[name] = []` pair can be written as `self._score_by_student.setdefault(student_name, []).append(score)` or with `defaultdict(list)`; the explicit version is clearer for learning.
- The notes block at the top of the file (class vs object, `self`, argument vs parameter vs attribute, the four kinds of methods) is a good reference.

### 2. Class attributes: shared default and counter
_Idea:_ Two values move from the object to the class: `PASS_MARK = 50` (the default pass mark) and `created = 0` (how many books were built). Written in the class body, they exist once and every book can read them. `__init__` takes `pass_mark=None`; only when a number is given does it store `self.PASS_MARK = pass_mark`, which creates an instance attribute with the same name and hides the class value for that one book. `passed` always reads `self.PASS_MARK`: Python looks on the object first and then on the class, so a book with its own mark uses it and every other book follows the class value. `__init__` ends with `Gradebook.created += 1`. Everything else is the same as approach 1.

**Complexity:** the same as approach 1 (the counter and the default add O(1) work per object). Space: the two class attributes exist once, O(1), plus the scores: O(total scores).

#### Code walkthrough: Approach 2 (only what is new)

| Element | What it does |
|---|---|
| `PASS_MARK = 50` and `created = 0` (in the class body, outside any method) | **Class attributes**: created once when the class is defined and shared by every object. Read as `Gradebook.PASS_MARK` or `self.PASS_MARK`. |
| `pass_mark: float \| None = None` | The type hint `float \| None` (3.10+) says "a number or `None`"; the default `None` means "the caller gave no pass mark". |
| `if pass_mark is not None:` | `is not None` tests identity with `None`; use it instead of `if pass_mark:` because `0` is a valid pass mark and is falsy. |
| `self.PASS_MARK = pass_mark` | Assigning through `self` always creates or changes an **instance** attribute, never the class one. The new instance attribute **shadows** (hides) the class attribute of the same name for this object only. |
| `self.PASS_MARK` (in `passed`) | Attribute lookup order: the object's own attributes first, then its class. One expression covers both cases. |
| `Gradebook.created += 1` | Short for `Gradebook.created = Gradebook.created + 1`; it changes the one shared counter. It sits after the checks, so a call rejected by `_validate_course` or `_validate_pass_mark` is not counted. |
| `book = cls(course, pass_mark)` | `from_dict` passes `pass_mark` (possibly `None`) straight on; the object built through `cls(...)` counts in `created` like any other. |

**Trace for the two kinds of book:** `math = Gradebook("Math", pass_mark=60)` → `pass_mark` is not `None` → `self.PASS_MARK = 60` is stored on `math`; `art = Gradebook("Art")` stores nothing. `math.passed(...)` finds `PASS_MARK` on the object (60); `art.passed(...)` does not find it on the object and falls back to the class (50). After `Gradebook.PASS_MARK = 80`, `art` follows (80) and `math` keeps 60. `Gradebook.created` went up by one for each of the objects built.

**Tests:** passes all 84 of Atharva's own tests for this approach, including the class-attribute ones (the counter, including objects built by `from_dict`, the default of 50, and changing the shared mark with `monkeypatch`); the whole file is 165 tests and all pass. Claude also ran the test file against 21 deliberately buggy versions of this approach (counter never incremented, incremented by 2 or before validation, a pass mark written to the class instead of the object, `passed` reading the class value or a hard-coded 50, the class value copied at build time, `from_dict` with the class name hard-coded or without the dict check, and the same validation and formatting bugs as approach 1). All were caught; the one that survived (validating `50` when `pass_mark` is `None`) behaves exactly like the original, so it is not a real bug.

Review notes:
- Correct on the first run of the tests, and the class attributes behave exactly as the problem asks.
- `created` is counted after validation, so a failed construction does not count.
- `Gradebook.created += 1` names the class, so objects of a subclass bump the same shared counter. `type(self).created += 1` would instead create a separate counter on each subclass. Either is fine; the first is what the problem wants.
- The error messages say "must be a float" although ints are accepted; "must be a number" (approach 1) is more accurate.
- Nothing checks a value assigned straight to `Gradebook.PASS_MARK`; the checks only run for values passed through `__init__`.
- The explanation in `passed` about object-then-class lookup is exactly the key fact of this approach.

## Mistakes / edge cases
- First submission: `letter_grade` skipped the score check, so `letter_grade(True)` returned `"F"` and `letter_grade(150)` returned `"A"`. Fix: call `Gradebook._validate_score(score)` first. His own tests caught it.
- `isinstance(True, int)` is `True`: without the extra `bool` check, `add_score("Asha", True)` would store the score `1`.
- Forgetting `self.` (`course` instead of `self.course`) reads a name that does not exist inside the other methods.
- Writing `Gradebook(...)` instead of `cls(...)` in `from_dict` works until someone calls it on a subclass.
- Returning `dict.keys()` from `students()` would hand out a live view, not a sorted list.

## Mistakes with class attributes
- `self.created += 1` looks like it updates the shared counter, but it reads the class value, adds 1 and stores the result as a NEW instance attribute on that one object; the class counter never changes. Use `Gradebook.created += 1`.
- `if pass_mark:` instead of `if pass_mark is not None:` treats a pass mark of `0` as "not given".
- Writing `Gradebook.PASS_MARK = pass_mark` inside `__init__` changes the default for every book, not just this one.

## Key takeaway
A class bundles data and the code that uses it: `__init__` puts the data on the object (`self.x`), instance methods read it through `self`, dunder methods let `len()`, `repr()` and `str()` work on it, a `@staticmethod` is a plain helper that lives in the class, and a `@classmethod` gets the class (`cls`) so it can build objects, including subclass objects. A class attribute is one value shared by every object; assigning through `self` creates an instance attribute that hides it for that object only, and reading through `self` finds the object's own value first and the class value second.
