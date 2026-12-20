"""Tests for every Class Basics: Gradebook solution and revisit. Run: pytest 01-object-oriented-python/class-basics-gradebook -v

Build an object from an approach with `book = approach("Math")`.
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


def make_book(approach, scores=None, course="Math", **kwargs):
    """Build a book and add every score from {student_name: [score, ...]}."""
    book = approach(course, **kwargs)
    for student_name, marks in (scores or {}).items():
        for mark in marks:
            book.add_score(student_name, mark)
    return book


# ---------------------------------------------------------------------------
# Building and reading
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_problem_statement_example(approach):
    book = make_book(approach, {"Asha": [80, 50], "Ben": [40]}, pass_mark=60)
    assert book.average("Asha") == 65.0
    assert book.passed("Asha") is True
    assert book.passed("Ben") is False
    assert book.students() == ["Asha", "Ben"]
    assert len(book) == 2
    assert str(book) == "Math: 2 students"


AVERAGES = [  # (scores, expected average)
    pytest.param([70], 70.0, id="one-score"),
    pytest.param([80, 50], 65.0, id="several-scores"),
    pytest.param([0, 100], 50.0, id="edges-0-and-100"),
    pytest.param([70.5, 80], 75.25, id="float-score"),
    pytest.param([90, 90, 90], 90.0, id="same-score-repeated"),
]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("marks, expected", AVERAGES)
def test_average(approach, marks, expected):
    book = make_book(approach, {"Asha": marks})
    assert book.average("Asha") == pytest.approx(expected)
    assert isinstance(book.average("Asha"), float)


PASSED_CASES = [  # (pass_mark, scores, expected)
    pytest.param(60, [60], True, id="exactly-the-pass-mark"),
    pytest.param(60, [59.9], False, id="just-below"),
    pytest.param(60, [80, 50], True, id="average-65-passes-60"),
    pytest.param(60, [40], False, id="average-40-fails-60"),
]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("pass_mark, marks, expected", PASSED_CASES)
def test_passed(approach, pass_mark, marks, expected):
    book = make_book(approach, {"Asha": marks}, pass_mark=pass_mark)
    assert book.passed("Asha") is expected


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_default_pass_mark_is_50(approach):
    book = make_book(approach, {"Asha": [50], "Ben": [49.9]})
    assert book.passed("Asha") is True
    assert book.passed("Ben") is False


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_custom_pass_mark_changes_the_result(approach):
    scores = {"Asha": [55]}
    assert make_book(approach, scores).passed("Asha") is True               # default 50
    assert make_book(approach, scores, pass_mark=60).passed("Asha") is False


# ---------------------------------------------------------------------------
# Students
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_students_sorted_whatever_the_order(approach):
    book = make_book(approach, {"Zoe": [70], "Carl": [60], "Asha": [90]})
    assert book.students() == ["Asha", "Carl", "Zoe"]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_students_returns_a_new_list(approach):
    book = make_book(approach, {"Asha": [90], "Ben": [70]})
    names = book.students()
    names.append("Intruder")
    names.clear()
    assert book.students() == ["Asha", "Ben"]
    assert book.students() is not book.students()


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_len_counts_students_not_scores(approach):
    book = make_book(approach, {"Asha": [80, 50, 70], "Ben": [40]})
    assert len(book) == 2


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_empty_book(approach):
    book = approach("Math")
    assert len(book) == 0
    assert book.students() == []


# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------
TEXT_CASES = [  # (scores, repr, str)
    pytest.param({}, "Gradebook('Math', students=0)", "Math: 0 students", id="zero-students"),
    pytest.param({"Asha": [90]}, "Gradebook('Math', students=1)", "Math: 1 student", id="one-student"),
    pytest.param({"Asha": [90], "Ben": [70]}, "Gradebook('Math', students=2)", "Math: 2 students", id="two-students"),
    pytest.param({"Asha": [90, 80, 70]}, "Gradebook('Math', students=1)", "Math: 1 student", id="many-scores-one-student"),
]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("scores, expected_repr, expected_str", TEXT_CASES)
def test_repr_and_str(approach, scores, expected_repr, expected_str):
    book = make_book(approach, scores)
    assert repr(book) == expected_repr
    assert str(book) == expected_str


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_repr_quotes_the_course(approach):
    assert repr(approach("Art")) == "Gradebook('Art', students=0)"


# ---------------------------------------------------------------------------
# Instances are independent
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_books_do_not_share_scores(approach):
    math = make_book(approach, {"Ben": [40]}, course="Math", pass_mark=60)
    art = make_book(approach, {"Ben": [95], "Cy": [70]}, course="Art")
    assert math.average("Ben") == 40.0
    assert art.average("Ben") == 95.0
    assert math.students() == ["Ben"]
    assert art.students() == ["Ben", "Cy"]
    assert len(math) == 1 and len(art) == 2


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_books_do_not_share_pass_marks(approach):
    strict = make_book(approach, {"Asha": [65]}, pass_mark=70)
    relaxed = make_book(approach, {"Asha": [65]}, pass_mark=40)
    assert strict.passed("Asha") is False
    assert relaxed.passed("Asha") is True


# ---------------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("method", ["average", "passed"])
def test_unknown_student_raises_keyerror(approach, method):
    book = make_book(approach, {"Asha": [80]})
    with pytest.raises(KeyError):
        getattr(book, method)("Zed")


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_unknown_student_on_empty_book(approach):
    with pytest.raises(KeyError):
        approach("Math").average("Asha")


BAD_COURSES = [
    pytest.param(5, TypeError, id="int"),
    pytest.param(None, TypeError, id="none"),
    pytest.param(["Math"], TypeError, id="list"),
    pytest.param("", ValueError, id="empty"),
    pytest.param("   ", ValueError, id="only-spaces"),
]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("course, exc", BAD_COURSES)
def test_bad_course(approach, course, exc):
    with pytest.raises(exc):
        approach(course)


BAD_PASS_MARKS = [
    pytest.param("50", TypeError, id="str"),
    pytest.param(True, TypeError, id="bool-true"),
    pytest.param(False, TypeError, id="bool-false"),
    pytest.param([50], TypeError, id="list"),
    pytest.param(-1, ValueError, id="below-0"),
    pytest.param(101, ValueError, id="above-100"),
    pytest.param(100.5, ValueError, id="float-above-100"),
]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("pass_mark, exc", BAD_PASS_MARKS)
def test_bad_pass_mark(approach, pass_mark, exc):
    with pytest.raises(exc):
        approach("Math", pass_mark)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("pass_mark", [0, 100, 50.5])
def test_pass_mark_edges_are_allowed(approach, pass_mark):
    assert approach("Math", pass_mark) is not None


BAD_ADDS = [  # (student_name, score, expected exception)
    pytest.param(7, 80, TypeError, id="student-int"),
    pytest.param(None, 80, TypeError, id="student-none"),
    pytest.param("", 80, ValueError, id="student-empty"),
    pytest.param("   ", 80, ValueError, id="student-only-spaces"),
    pytest.param("Asha", "90", TypeError, id="score-str"),
    pytest.param("Asha", True, TypeError, id="score-bool"),
    pytest.param("Asha", None, TypeError, id="score-none"),
    pytest.param("Asha", -1, ValueError, id="score-below-0"),
    pytest.param("Asha", 100.5, ValueError, id="score-above-100"),
]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("student_name, score, exc", BAD_ADDS)
def test_bad_add_score(approach, student_name, score, exc):
    book = approach("Math")
    with pytest.raises(exc):
        book.add_score(student_name, score)
    assert len(book) == 0          # a bad call records nothing
    assert book.students() == []


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_bad_score_leaves_existing_student_untouched(approach):
    book = make_book(approach, {"Asha": [80, 60]})
    with pytest.raises(ValueError):
        book.add_score("Asha", 500)
    assert book.average("Asha") == 70.0


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("score", [0, 100, 70.5])
def test_score_edges_are_allowed(approach, score):
    book = approach("Math")
    book.add_score("Asha", score)
    assert book.average("Asha") == pytest.approx(score)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_add_score_returns_none(approach):
    assert approach("Math").add_score("Asha", 80) is None


# ---------------------------------------------------------------------------
# Static method: letter_grade
# ---------------------------------------------------------------------------
GRADES = [  # (score, letter)
    pytest.param(100, "A", id="100"),
    pytest.param(90, "A", id="90"),
    pytest.param(89.9, "B", id="89.9"),
    pytest.param(80, "B", id="80"),
    pytest.param(79.9, "C", id="79.9"),
    pytest.param(70, "C", id="70"),
    pytest.param(69.9, "D", id="69.9"),
    pytest.param(60, "D", id="60"),
    pytest.param(59.9, "F", id="59.9"),
    pytest.param(0, "F", id="0"),
]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("score, letter", GRADES)
def test_letter_grade_on_the_class_and_on_an_object(approach, score, letter):
    assert approach.target.letter_grade(score) == letter    # through the class
    assert approach("Math").letter_grade(score) == letter   # through an object


BAD_GRADE_SCORES = [
    pytest.param("90", TypeError, id="str"),
    pytest.param(True, TypeError, id="bool"),
    pytest.param(None, TypeError, id="none"),
    pytest.param(-1, ValueError, id="below-0"),
    pytest.param(100.5, ValueError, id="above-100"),
]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("score, exc", BAD_GRADE_SCORES)
def test_letter_grade_bad_score(approach, score, exc):
    with pytest.raises(exc):
        approach.target.letter_grade(score)


# ---------------------------------------------------------------------------
# Class method: from_dict
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_from_dict_matches_a_book_built_with_add_score(approach):
    data = {"Asha": [80, 50], "Ben": [40]}
    built = approach.target.from_dict("Math", data, pass_mark=60)
    manual = make_book(approach, data, pass_mark=60)
    assert built.students() == manual.students()
    assert len(built) == len(manual)
    assert built.average("Asha") == manual.average("Asha")
    assert built.average("Ben") == manual.average("Ben")
    assert built.passed("Asha") is manual.passed("Asha")
    assert str(built) == str(manual)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_from_dict_returns_a_gradebook(approach):
    book = approach.target.from_dict("Math", {"Asha": [80]})
    assert isinstance(book, approach.target)
    assert book.course == "Math"


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_from_dict_skips_students_with_no_scores(approach):
    book = approach.target.from_dict("Math", {"Asha": [90], "Cy": []})
    assert book.students() == ["Asha"]
    assert len(book) == 1


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_from_dict_default_pass_mark(approach):
    book = approach.target.from_dict("Math", {"Asha": [50]})
    assert book.passed("Asha") is True


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("not_a_dict", [[("Asha", [80])], "Asha", None, 5])
def test_from_dict_requires_a_dict(approach, not_a_dict):
    with pytest.raises(TypeError):
        approach.target.from_dict("Math", not_a_dict)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_from_dict_bad_data_follows_the_normal_rules(approach):
    with pytest.raises(ValueError):
        approach.target.from_dict("Math", {"Asha": [500]})
    with pytest.raises(TypeError):
        approach.target.from_dict(5, {"Asha": [80]})


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_from_dict_on_a_subclass_returns_the_subclass(approach):
    class Sub(approach.target):
        pass

    book = Sub.from_dict("Art", {"Asha": [90]})
    assert type(book) is Sub          # fails if cls was replaced by Gradebook


# ---------------------------------------------------------------------------
# passed() calls self.average()
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_passed_uses_self_average(approach):
    class AlwaysHigh(approach.target):
        def average(self, student_name):
            return 99

    class AlwaysLow(approach.target):
        def average(self, student_name):
            return 0

    high = AlwaysHigh("Math", 50)
    high.add_score("Asha", 10)        # the real average (10) would fail
    assert high.passed("Asha") is True

    low = AlwaysLow("Math", 50)
    low.add_score("Asha", 100)        # the real average (100) would pass
    assert low.passed("Asha") is False


# ---------------------------------------------------------------------------
# Class attributes (approach 2 only)
# ---------------------------------------------------------------------------
CLASS_ATTRIBUTE_APPROACHES = [a for a in APPROACHES if "class_attributes" in a.name]


@pytest.mark.parametrize("approach", CLASS_ATTRIBUTE_APPROACHES, ids=repr)
def test_created_counts_every_object(approach):
    cls = approach.target
    before = cls.created
    approach("Math")
    assert cls.created == before + 1
    cls.from_dict("Art", {"Asha": [90]})        # from_dict builds one more object
    assert cls.created == before + 2


@pytest.mark.parametrize("approach", CLASS_ATTRIBUTE_APPROACHES, ids=repr)
def test_default_pass_mark_is_a_class_attribute(approach):
    assert approach.target.PASS_MARK == 50


@pytest.mark.parametrize("approach", CLASS_ATTRIBUTE_APPROACHES, ids=repr)
def test_changing_the_class_pass_mark(approach, monkeypatch):
    cls = approach.target
    shared = make_book(approach, {"Asha": [60]})                  # no pass_mark of its own
    own = make_book(approach, {"Asha": [60]}, pass_mark=40)       # keeps its own 40
    assert shared.passed("Asha") is True                          # 60 >= 50
    monkeypatch.setattr(cls, "PASS_MARK", 70)                     # restored after the test
    assert shared.passed("Asha") is False                         # 60 < 70
    assert own.passed("Asha") is True                             # 60 >= 40
