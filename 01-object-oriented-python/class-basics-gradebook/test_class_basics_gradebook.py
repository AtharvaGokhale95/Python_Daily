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
  Static and class methods
   14. letter_grade at the edges: 90 -> A, 89.9 -> B, 80 -> B, 70 -> C, 60 -> D, 59.9 -> F, 0 -> F,
       100 -> A. Call it on the CLASS (Gradebook.letter_grade(85), i.e. approach.target) and on an
       object (book.letter_grade(85)); both give the same answer. Bad score -> TypeError / ValueError.
   15. from_dict builds a book that matches one built with add_score: same students(), averages and
       len; a student with [] is not added; a non-dict -> TypeError.
   16. from_dict on a SUBCLASS (class Sub(approach.target): pass) returns a Sub:
       type(Sub.from_dict("Art", {"Asha": [90]})) is Sub. This fails if cls was replaced by Gradebook.
  Calling another method through self
   17. passed() really uses self.average(): make a subclass that overrides average() to always return
       99 (or 0), give a student a real score that would give the opposite answer, and check that
       passed() follows the override.
  Class attributes (approach 2 only: skip the test when `hasattr(approach.target, "created")` is False)
   18. Gradebook.created goes up by one for every object built (compare before and after), including
       objects built by from_dict.
   19. Gradebook.PASS_MARK is 50 by default; setting it to 70 changes passed() for a book built
       without pass_mark, but NOT for a book built with pass_mark=40. Put it back to 50 at the end
       of the test (or use monkeypatch.setattr) so other tests are not affected.

When you're done, Claude runs your tests against deliberately buggy versions
of Gradebook to see which bugs they catch.
"""
import pytest

from helpers import classes

APPROACHES = classes(__file__, "Gradebook")

# TODO: your tests here
