"""
Class Basics: Gradebook | Approach 2: Class attributes (shared default and counter)
Topic: Object-Oriented Python | Difficulty: Easy
No LeetCode page (OOP problem, roadmap #1).

Build a class Gradebook that keeps the scores of one course.

  Gradebook(course, pass_mark=50)
      course     non-empty str (TypeError if not a str, ValueError if empty or only spaces)
      pass_mark  int or float from 0 to 100 (TypeError if not a number or a bool,
                 ValueError if outside 0..100)
  add_score(student_name, score) -> None
      student_name  non-empty str; score is an int or float from 0 to 100 (bool is NOT a number
                 here). A student can have many scores; each call adds one.
      Bad student_name/score -> same TypeError / ValueError rules as above.
  average(student_name) -> float      mean of that student's scores; unknown student -> KeyError
  passed(student_name) -> bool        average >= pass_mark; unknown student -> KeyError
  students() -> list[str]        student names A to Z, a NEW list on every call
  len(book)                      number of students that have at least one score
  repr(book)                     Gradebook('Math', students=2)
  str(book)                      "Math: 2 students"   (singular: "Math: 1 student")
  Gradebook.letter_grade(score) -> str      @staticmethod: "A" for 90 and up, "B" for 80 and up,
                                            "C" 70+, "D" 60+, otherwise "F". Same score rules
                                            as add_score. Works on the class AND on an object.
  Gradebook.from_dict(course, scores, pass_mark=...) -> Gradebook
                                            @classmethod: scores is {student_name: [score, ...]};
                                            builds the book with cls(...) and add_score, so a
                                            subclass gets a subclass back. Not a dict -> TypeError.
                                            A student with an empty list is not added.
  passed() must get the average by calling self.average(student_name), not by redoing the maths.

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

What this problem teaches (the facts to get right):
  - A class is the blueprint (an abstraction of one kind of thing: its data and behaviour);
    an object is one instance built from it. Gradebook("Math") and Gradebook("Art") are two objects.
  - self is the object the method was called on, NOT the class: book.add_score(...) means
    Gradebook.add_score(book, ...). Use self.x to reach that object's data and self.method()
    to call another method of the same object.
  - __init__ initializes the new object (it runs right after the object is created; without
    one, Python uses the empty __init__ from object). Attributes set with self.x = ... belong to one object.
  - A class attribute is written in the class body and shared; lookup goes object first, then class.
  - @staticmethod has no self and no cls (a plain function that lives in the class) and works
    through the class or an object. @classmethod gets cls, the class it was called on
    (a subclass if called on a subclass); use it for alternative constructors.

Idea: TODO
Time: TODO | Space: TODO
"""


# ===========================================================================
# YOUR CODE GOES BELOW. Each comment says what the function below it must do.
# Add the parameters, decorators and the body yourself. (`pass` is only there so the
# file is valid Python; replace it.) Test with: pytest 01-object-oriented-python/class-basics-gradebook -v
# ===========================================================================
# Input checks: write them in the _validate_* static methods at the bottom of the class:
#   course: not a str -> TypeError; empty / only spaces -> ValueError
#   pass_mark: bool or not int/float -> TypeError; outside 0..100 -> ValueError
#   student_name: not a str -> TypeError; empty / only spaces -> ValueError
#   score: bool or not int/float -> TypeError; outside 0..100 -> ValueError
# Do every check BEFORE you change anything, so a bad call leaves the book untouched.

# The test file looks for a class named Gradebook.
class Gradebook:
    # CLASS ATTRIBUTES: write these two lines here, in the class body, outside any method:
    #   PASS_MARK = 50      the default pass mark every Gradebook shares
    #   created = 0         how many Gradebook objects have been built

    # __init__(course, pass_mark=...) -- first parameter is self
    # pass_mark defaults to None. When it is None store nothing: the object then reads the shared
    # class PASS_MARK. When a number is given, check it and store it on THIS object as
    # self.PASS_MARK (it hides the class value for this one book). Check course too, create the
    # empty dict student_name -> list of scores, and add 1 to the class counter created.
    # passed() must compare the average with self.PASS_MARK.
    def __init__():
        pass

    # add_score(student_name, score)
    # Check student_name and score, then append the score to that student's list
    # (create the list the first time the student appears).
    def add_score():
        pass

    # average(student_name)
    # Unknown student -> KeyError. Otherwise sum(scores) / len(scores).
    def average():
        pass

    # passed(student_name)
    # True when the student's average is >= the pass mark. Get the average by CALLING
    # self.average(student_name); do not redo the maths here.
    def passed():
        pass

    # students()
    # The student names sorted A to Z, as a NEW list on every call.
    def students():
        pass

    # __len__()
    # Number of students.
    def __len__():
        pass

    # __repr__()
    # Gradebook('Math', students=2)   (use !r for the course)
    def __repr__():
        pass

    # __str__()
    # "Math: 2 students", but "Math: 1 student" when there is exactly one.
    def __str__():
        pass

    # letter_grade(score) -- a STATIC method: decorate it with @staticmethod, no self, no cls.
    # Check the score, then: 90+ "A", 80+ "B", 70+ "C", 60+ "D", otherwise "F".
    def letter_grade():
        pass

    # from_dict(course, scores, pass_mark=...) -- a CLASS method: decorate it with @classmethod,
    # first parameter is cls.
    # scores is {student_name: [score, ...]}. Not a dict -> TypeError. Build the book with cls(...)
    # (NOT Gradebook(...)), call add_score for every score, and return the book. A student whose
    # list is empty is simply never added.
    # (pass_mark defaults to None here as well.)
    def from_dict():
        pass

    # _validate_course(course) -- a STATIC method: decorate it with @staticmethod, no self.
    # Not a str -> raise TypeError. Empty or only spaces -> raise ValueError. Otherwise do nothing.
    # (Call it from __init__ as self._validate_course(course).)
    def _validate_course():
        pass

    # _validate_pass_mark(pass_mark) -- a STATIC method (@staticmethod).
    # A bool, or not an int/float -> TypeError. Outside 0..100 -> ValueError. Otherwise do nothing.
    def _validate_pass_mark():
        pass

    # _validate_student(student_name) -- a STATIC method (@staticmethod).
    # Not a str -> TypeError. Empty or only spaces -> ValueError. Otherwise do nothing.
    def _validate_student():
        pass

    # _validate_score(score) -- a STATIC method (@staticmethod).
    # A bool, or not an int/float -> TypeError. Outside 0..100 -> ValueError. Otherwise do nothing.
    # letter_grade (also static) can call it as Gradebook._validate_score(score).
    def _validate_score():
        pass

# ===========================================================================
# Quick demo: run this file directly and compare each printed line with the comment.
# It only runs cleanly once every method above is written.
# ===========================================================================
if __name__ == "__main__":
    # ---- class attributes: they exist before any object does ----------------
    print("--- class attributes (shared) ---")
    print("Gradebook.PASS_MARK =", Gradebook.PASS_MARK)           # 50
    print("Gradebook.created   =", Gradebook.created)             # 0

    # ---- objects that are created -------------------------------------------
    print("\n--- creating objects ---")
    math = Gradebook("Math", pass_mark=60)      # has its OWN pass mark
    art = Gradebook("Art")                      # no pass_mark given: reads the shared class value
    empty = Gradebook("Music")                  # no scores yet

    print("math :", repr(math), "| course =", math.course)        # math : Gradebook('Math', students=0) | course = Math
    print("art  :", repr(art), "| course =", art.course)          # art  : Gradebook('Art', students=0) | course = Art
    print("empty:", repr(empty), "| course =", empty.course)      # empty: Gradebook('Music', students=0) | course = Music
    print("math.PASS_MARK =", math.PASS_MARK)                     # 60  (found on the object)
    print("art.PASS_MARK  =", art.PASS_MARK)                      # 50  (not on the object, so found on the class)
    print("math has its own PASS_MARK?", "PASS_MARK" in vars(math))   # True
    print("art has its own PASS_MARK? ", "PASS_MARK" in vars(art))    # False
    print("Gradebook.created =", Gradebook.created)               # 3  (one per object built)
    print("math is art?", math is art)                            # False: two separate objects
    print("same scores dict?", math._score_by_student is art._score_by_student)   # False
    print("math scores dict:", math._score_by_student)            # {}  (empty to begin with)

    # ---- data that is added: add_score (instance method) --------------------
    print("\n--- add_score ---")
    print("add_score returns:", math.add_score("Asha", 80))       # None: it changes the book, returns nothing
    print("after Asha 80  ->", math._score_by_student)            # {'Asha': [80]}
    math.add_score("Asha", 50)                  # a second score for the same student
    print("after Asha 50  ->", math._score_by_student)            # {'Asha': [80, 50]}
    math.add_score("Ben", 40)
    print("after Ben 40   ->", math._score_by_student)            # {'Asha': [80, 50], 'Ben': [40]}
    art.add_score("Ben", 95)                    # same name, different book
    art.add_score("Cy", 72.5)                   # a float score
    print("art scores     ->", art._score_by_student)             # {'Ben': [95], 'Cy': [72.5]}
    print("math scores    ->", math._score_by_student)            # unchanged by what happened in art
    print("empty scores   ->", empty._score_by_student)           # {}

    # bad input: raises an error and records nothing
    try:
        math.add_score("Dan", 500)              # score above 100
    except ValueError as error:
        print("bad score      ->", error)                         # score must be between 0 and 100, got 500
    print("math scores    ->", math._score_by_student)            # still no Dan

    # ---- average ------------------------------------------------------------
    print("\n--- average ---")
    print(math.average("Asha"))                 # 65.0
    print(math.average("Ben"))                  # 40.0
    print(art.average("Ben"))                   # 95.0
    print(art.average("Cy"))                    # 72.5

    # ---- passed -------------------------------------------------------------
    print("\n--- passed ---")
    print(math.passed("Asha"))                  # True  (65.0 >= 60, the pass mark on math itself)
    print(math.passed("Ben"))                   # False (40.0 < 60)
    print(art.passed("Cy"))                     # True  (72.5 >= 50, the shared class pass mark)

    # ---- students -----------------------------------------------------------
    print("\n--- students ---")
    print(math.students())                      # ['Asha', 'Ben']
    print(art.students())                       # ['Ben', 'Cy']
    print(empty.students())                     # []

    # ---- __len__, __repr__, __str__ -----------------------------------------
    print("\n--- len, repr, str ---")
    print(len(math), len(art), len(empty))      # 2 2 0
    print(repr(math))                           # Gradebook('Math', students=2)
    print(repr(art))                            # Gradebook('Art', students=2)
    print(str(math))                            # Math: 2 students
    print(str(empty))                           # Music: 0 students
    one = Gradebook("Biology")
    one.add_score("Eve", 88)
    print(str(one))                             # Biology: 1 student

    # ---- letter_grade (static method): through the class and through an object --
    print("\n--- letter_grade ---")
    print(Gradebook.letter_grade(92))           # A
    print(math.letter_grade(85))                # B
    print(math.letter_grade(55))                # F

    # ---- from_dict (class method) -------------------------------------------
    print("\n--- from_dict ---")
    before = Gradebook.created
    physics = Gradebook.from_dict("Physics", {"Asha": [90, 70], "Cy": [60], "Dan": []}, pass_mark=65)
    print(repr(physics))                        # Gradebook('Physics', students=2)
    print(physics._score_by_student)            # {'Asha': [90, 70], 'Cy': [60]}  (Dan has no scores, so not added)
    print(physics)                              # Physics: 2 students
    print(physics.average("Asha"))              # 80.0
    print(physics.passed("Cy"))                 # False (60.0 < 65, the pass mark on physics itself)
    print("objects built by from_dict:", Gradebook.created - before)    # 1

    # ---- changing the shared class attribute --------------------------------
    print("\n--- changing Gradebook.PASS_MARK ---")
    print("before: art.passed('Cy') =", art.passed("Cy"))         # True  (72.5 >= 50)
    Gradebook.PASS_MARK = 80                    # change the ONE shared value
    print("PASS_MARK now: art =", art.PASS_MARK, "| empty =", empty.PASS_MARK, "| math =", math.PASS_MARK)   # 80 80 60
    print("after:  art.passed('Cy') =", art.passed("Cy"))         # False (72.5 < 80): art follows the class
    print("after:  math.passed('Asha') =", math.passed("Asha"))   # True  (65.0 >= 60): math keeps its own 60
    Gradebook.PASS_MARK = 50                    # put it back
    print("Gradebook.created =", Gradebook.created)               # 5  (math, art, empty, one, physics)

