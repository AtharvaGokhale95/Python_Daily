"""
Class Basics: Gradebook | Approach 2: Class attributes (shared default and counter)
Topic: Object-Oriented Python | Difficulty: Easy
No LeetCode page (OOP problem, roadmap #1).

Build a class Gradebook that keeps the scores of one course.

  Gradebook(course, pass_mark=50)
      course     non-empty str (TypeError if not a str, ValueError if empty or only spaces)
      pass_mark  int or float from 0 to 100 (TypeError if not a number or a bool,
                 ValueError if outside 0..100)
  add_score(student, score) -> None
      student    non-empty str; score is an int or float from 0 to 100 (bool is NOT a number
                 here). A student can have many scores; each call adds one.
      Bad student/score -> same TypeError / ValueError rules as above.
  average(student) -> float      mean of that student's scores; unknown student -> KeyError
  passed(student) -> bool        average >= pass_mark; unknown student -> KeyError
  students() -> list[str]        student names A to Z, a NEW list on every call
  len(book)                      number of students that have at least one score
  repr(book)                     Gradebook('Math', students=2)
  str(book)                      "Math: 2 students"   (singular: "Math: 1 student")

Example:
    book = Gradebook("Math", pass_mark=60)
    book.add_score("Asha", 80); book.add_score("Asha", 50); book.add_score("Ben", 40)
    book.average("Asha") -> 65.0      book.passed("Asha") -> True      book.passed("Ben") -> False
    book.students() -> ["Asha", "Ben"]   len(book) -> 2   str(book) -> "Math: 2 students"

Approach 2: same behaviour, but two values live on the CLASS, not on each object:
  PASS_MARK = 50     the default pass mark every Gradebook shares
  created = 0        how many Gradebook objects have been built (bump it in __init__)
Gradebook(course, pass_mark=None): when pass_mark is None the book uses the shared
class value; when a number is given, store it on THAT object only (self.PASS_MARK = ...),
which hides the class value for that one book. passed() always reads self.PASS_MARK.
So: Gradebook.PASS_MARK = 70 changes every book that has no pass_mark of its own, and a
book built with pass_mark=40 keeps 40.

Idea: TODO
Time: TODO | Space: TODO
"""


class Gradebook:
    PASS_MARK = 50     # shared default (class attribute)
    created = 0        # how many gradebooks exist (class attribute)

    def __init__(self, course: str, pass_mark: float | None = None) -> None:
        """Create an empty gradebook; pass_mark=None means "use the class PASS_MARK"."""
        self._validate_course(course)
        if pass_mark is not None:
            self._validate_pass_mark(pass_mark)
        raise NotImplementedError


    def add_score(self, student: str, score: float) -> None:
        """Record one score for a student.

        Raises:
            TypeError / ValueError: bad student or score (see the rules above).
        """
        self._validate_student(student)
        self._validate_score(score)
        raise NotImplementedError

    def average(self, student: str) -> float:
        """Mean of the student's scores. Raises KeyError for an unknown student."""
        raise NotImplementedError

    def passed(self, student: str) -> bool:
        """True when the student's average is at least the pass mark. KeyError if unknown."""
        raise NotImplementedError

    def students(self) -> list[str]:
        """Student names, A to Z, as a new list."""
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def __repr__(self) -> str:
        raise NotImplementedError

    def __str__(self) -> str:
        raise NotImplementedError

    @staticmethod
    def _validate_course(course: str) -> None:
        if not isinstance(course, str):
            raise TypeError(f"course must be a str, got {type(course).__name__}")
        if not course.strip():
            raise ValueError("course must not be empty")

    @staticmethod
    def _validate_pass_mark(pass_mark: float) -> None:
        if isinstance(pass_mark, bool) or not isinstance(pass_mark, (int, float)):
            raise TypeError(f"pass_mark must be a number, got {type(pass_mark).__name__}")
        if not 0 <= pass_mark <= 100:
            raise ValueError(f"pass_mark must be between 0 and 100, got {pass_mark}")

    @staticmethod
    def _validate_student(student: str) -> None:
        if not isinstance(student, str):
            raise TypeError(f"student must be a str, got {type(student).__name__}")
        if not student.strip():
            raise ValueError("student must not be empty")

    @staticmethod
    def _validate_score(score: float) -> None:
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise TypeError(f"score must be a number, got {type(score).__name__}")
        if not 0 <= score <= 100:
            raise ValueError(f"score must be between 0 and 100, got {score}")


if __name__ == "__main__":
    book = Gradebook("Math", pass_mark=60)
    book.add_score("Asha", 80)
    book.add_score("Asha", 50)
    book.add_score("Ben", 40)
    print(book.average("Asha"))    # 65.0
    print(book.passed("Asha"))     # True
    print(book.passed("Ben"))      # False
    print(book.students())         # ['Asha', 'Ben']
    print(len(book), repr(book), str(book))   # 2 Gradebook('Math', students=2) Math: 2 students
