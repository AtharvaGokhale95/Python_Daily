"""
Class Basics: Gradebook | Approach 1: Instance attributes only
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
  Gradebook.letter_grade(score) -> str      @staticmethod: "A" for 90 and up, "B" for 80 and up,
                                            "C" 70+, "D" 60+, otherwise "F". Same score rules
                                            as add_score. Works on the class AND on an object.
  Gradebook.from_dict(course, scores, pass_mark=...) -> Gradebook
                                            @classmethod: scores is {student: [score, ...]};
                                            builds the book with cls(...) and add_score, so a
                                            subclass gets a subclass back. Not a dict -> TypeError.
                                            A student with an empty list is not added.
  passed() must get the average by calling self.average(student), not by redoing the maths.

Example:
    book = Gradebook("Math", pass_mark=60)
    book.add_score("Asha", 80); book.add_score("Asha", 50); book.add_score("Ben", 40)
    book.average("Asha") -> 65.0      book.passed("Asha") -> True      book.passed("Ben") -> False
    book.students() -> ["Asha", "Ben"]   len(book) -> 2   str(book) -> "Math: 2 students"

Approach 1: keep EVERYTHING on the instance. __init__ stores course, pass_mark and a dict
of scores on self; every method reads them through self. Nothing is shared between two
Gradebook objects, so changing one book never affects another.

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


# ---------------------------------------------------------------------------
# Notes: the basics of a class and self
# ---------------------------------------------------------------------------
#
# 1. Class
#    A class is an abstraction (blueprint) of an entity whose objects share
#    common properties and methods.
#
# 2. Properties and methods of the class
#    Gradebook has these common properties:
#      - course
#      - pass_mark
#    Gradebook has these methods:
#      - add_score
#      - average
#    Code (methods) is stored once, on the class.
#    Data (properties) is stored on each object, so every object has its own copy.
#
# 3. Object
#    book = Gradebook("Math") -> book is an object of the class Gradebook,
#    i.e. one instance of the class. A class can have many objects:
#    book1, book2, book3, ...
#
# 4. One object, two names
#    book and self are the same object in memory, with two names:
#      - book: the name used by the caller
#      - self: the name used inside the method
#    Why two names:
#      - The class is written before any object exists, so the method cannot
#        know what name the caller will use (book, book1, math_book, ...).
#      - The class can have many objects. self is bound fresh on every method
#        call, to whichever object the call was made on.
#
# 5. What exactly is self
#    - self is the first parameter of an instance method.
#    - It holds a reference to the object the method was called on.
#    - Through it, a method reaches that object's data (self.course) and its
#      other methods (self.average(...)).
#    - A method needs some way to say "the data of the object I'm working on",
#      and self is that handle.
#    - book.add_score("Asha", 80) is the same as Gradebook.add_score(book, "Asha", 80).
#
# 6. Argument vs parameter vs attribute
#    - Argument:  the VALUE the caller passes in the call.      Gradebook("Math", 60)
#    - Parameter: the NAME in the def that receives that value. def __init__(self, course, pass_mark)
#    - Attribute: the data stored ON THE OBJECT (self.x = ...). self.course, self.pass_mark
#
#    Flow:  argument  ->  parameter  ->  attribute
#           (the call)    (the def)      (the object)
#
#    Example A: __init__ (the value is stored, so it becomes an attribute)
#        book = Gradebook("Math", 60)
#                          ^      ^
#                          arguments (values passed by the caller)
#
#        def __init__(self, course, pass_mark=50):
#                           ^       ^
#                           parameters (names that receive "Math" and 60)
#            self.course = course        # attribute = parameter
#            self.pass_mark = pass_mark  # attribute = parameter
#
#        After __init__ returns, the parameters course and pass_mark are gone.
#        The attributes book.course and book.pass_mark stay for as long as book exists.
#
#    Example B: a non-__init__ method (add_score)
#        book.add_score("Asha", 80)
#                        ^       ^
#                        arguments
#
#        def add_score(self, student, score):
#                            ^        ^
#                            parameters (names that receive "Asha" and 80)
#            self._scores[student].append(score)
#            # student and score are only used here, then they disappear.
#            # The data that stays is the attribute self._scores, which now holds the score.
#
#    Key points:
#      - An argument does NOT become an attribute by itself. It only does if the
#        method assigns it: self.x = x. Otherwise it is lost when the call ends.
#      - Parameters live for one call. Attributes live as long as the object.
#      - Parameters are used by their bare name (course). Attributes use the dot
#        (self.course inside a method, book.course outside).
#      - self is also a parameter: Python fills it in with the object for you.
# ---------------------------------------------------------------------------


# Your own comments from the class body, kept exactly as you wrote them:
    # __init__ sets up the new object                                                                                                
# Constructor method
# book = Gradebook("Math", pass_mark = 60) -> object of class Gradebook

# ===========================================================================
# YOUR CODE GOES BELOW. Each comment says what the function below it must do.
# Add the parameters, decorators and the body yourself. (`pass` is only there so the
# file is valid Python; replace it.) Test with: pytest 01-object-oriented-python/class-basics-gradebook -v
# ===========================================================================
# Input checks: write them in the _validate_* static methods at the bottom of the class:
#   course: not a str -> TypeError; empty / only spaces -> ValueError
#   pass_mark: bool or not int/float -> TypeError; outside 0..100 -> ValueError
#   student: not a str -> TypeError; empty / only spaces -> ValueError
#   score: bool or not int/float -> TypeError; outside 0..100 -> ValueError
# Do every check BEFORE you change anything, so a bad call leaves the book untouched.

# The test file looks for a class named Gradebook.
class Gradebook:

    # __init__(course, pass_mark=...) -- first parameter is self
    # Check course and pass_mark (default pass_mark is 50), then store them on self
    # (self.course, self.pass_mark) plus an empty dict that maps student -> list of scores.
    def __init__():
        pass

    # add_score(student, score)
    # Check student and score, then append the score to that student's list
    # (create the list the first time the student appears).
    def add_score():
        pass

    # average(student)
    # Unknown student -> KeyError. Otherwise sum(scores) / len(scores).
    def average():
        pass

    # passed(student)
    # True when the student's average is >= the pass mark. Get the average by CALLING
    # self.average(student); do not redo the maths here.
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
    # scores is {student: [score, ...]}. Not a dict -> TypeError. Build the book with cls(...)
    # (NOT Gradebook(...)), call add_score for every score, and return the book. A student whose
    # list is empty is simply never added.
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

    # _validate_student(student) -- a STATIC method (@staticmethod).
    # Not a str -> TypeError. Empty or only spaces -> ValueError. Otherwise do nothing.
    def _validate_student():
        pass

    # _validate_score(score) -- a STATIC method (@staticmethod).
    # A bool, or not an int/float -> TypeError. Outside 0..100 -> ValueError. Otherwise do nothing.
    # letter_grade (also static) can call it as Gradebook._validate_score(score).
    def _validate_score():
        pass

# ===========================================================================
# At the very bottom, add an  if __name__ == "__main__":  block that builds a small
# example and prints the results (see the example in the problem statement above).
# ===========================================================================
