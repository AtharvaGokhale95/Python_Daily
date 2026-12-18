"""Tests for every Class Basics: Gradebook solution and revisit. Run: pytest 01-object-oriented-python/class-basics-gradebook -v

YOU write this file. Build an object from an approach with `book = approach("Math")`.
`approach.target` is the class itself (use it for class attributes such as
Gradebook.created). Start with plain test_ functions and assert; move to
pytest.raises and @pytest.mark.parametrize when you're ready.
two-sum/test_two_sum.py shows the full layout.

Test plan (what to cover; you choose the exact values):
  Building and reading
    1. The example from the problem statement (average, passed, students, len, str).
    2. average with one score, with several scores, with a float score (use pytest.approx).
    3. passed at exactly the pass mark (True), just below it (False); default pass mark 50.
    4. A custom pass_mark (e.g. 60) changes the result of passed().
  Students
    5. students() is sorted A to Z whatever order scores were added.
    6. students() returns a NEW list: changing it does not change the book.
    7. len(book) counts students, not scores; an empty book has len 0 and students() == [].
  Text
    8. repr(book) -> Gradebook('Math', students=2); str(book) -> "Math: 2 students" and
       "Math: 1 student" (singular), "Math: 0 students".
  Instances are independent
    9. Two books with different scores / pass marks do not affect each other.
  Errors
   10. average / passed for an unknown student -> KeyError.
   11. Bad course: 5, None -> TypeError; "", "   " -> ValueError.
   12. Bad pass_mark: "50", True -> TypeError; -1, 101 -> ValueError.
   13. Bad student: 7 -> TypeError; "" -> ValueError. Bad score: "90", True, None -> TypeError;
       -1, 100.5 -> ValueError. A bad score must NOT be recorded (the student is not added).
  Class attributes (approach 2 only: skip the test when `hasattr(approach.target, "created")` is False)
   14. Gradebook.created goes up by one for every object built (compare before and after).
   15. Gradebook.PASS_MARK is 50 by default; setting it to 70 changes passed() for a book built
       without pass_mark, but NOT for a book built with pass_mark=40. Put it back to 50 at the end
       of the test (or use monkeypatch.setattr) so other tests are not affected.

When you're done, Claude runs your tests against deliberately buggy versions
of Gradebook to see which bugs they catch.
"""
import pytest

from helpers import classes

APPROACHES = classes(__file__, "Gradebook")

# TODO: your tests here
