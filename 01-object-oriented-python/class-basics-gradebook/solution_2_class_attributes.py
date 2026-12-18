# Class Basics: Gradebook | Approach 2: Class attributes (shared default and counter)
# Topic: Object-Oriented Python | Difficulty: Easy
# No LeetCode page (OOP problem, roadmap #1).
#
# Build a class Gradebook that keeps the scores of one course.
#
#   Gradebook(course, pass_mark=50)
#       course     non-empty str (TypeError if not a str, ValueError if empty or only spaces)
#       pass_mark  int or float from 0 to 100 (TypeError if not a number or a bool,
#                  ValueError if outside 0..100)
#   add_score(student, score) -> None
#       student    non-empty str; score is an int or float from 0 to 100 (bool is NOT a number
#                  here). A student can have many scores; each call adds one.
#       Bad student/score -> same TypeError / ValueError rules as above.
#   average(student) -> float      mean of that student's scores; unknown student -> KeyError
#   passed(student) -> bool        average >= pass_mark; unknown student -> KeyError
#   students() -> list[str]        student names A to Z, a NEW list on every call
#   len(book)                      number of students that have at least one score
#   repr(book)                     Gradebook('Math', students=2)
#   str(book)                      "Math: 2 students"   (singular: "Math: 1 student")
#   Gradebook.letter_grade(score) -> str      @staticmethod: "A" for 90 and up, "B" for 80 and up,
#                                             "C" 70+, "D" 60+, otherwise "F". Same score rules
#                                             as add_score. Works on the class AND on an object.
#   Gradebook.from_dict(course, scores, pass_mark=...) -> Gradebook
#                                             @classmethod: scores is {student: [score, ...]};
#                                             builds the book with cls(...) and add_score, so a
#                                             subclass gets a subclass back. Not a dict -> TypeError.
#                                             A student with an empty list is not added.
#   passed() must get the average by calling self.average(student), not by redoing the maths.
#
# Example:
#     book = Gradebook("Math", pass_mark=60)
#     book.add_score("Asha", 80); book.add_score("Asha", 50); book.add_score("Ben", 40)
#     book.average("Asha") -> 65.0      book.passed("Asha") -> True      book.passed("Ben") -> False
#     book.students() -> ["Asha", "Ben"]   len(book) -> 2   str(book) -> "Math: 2 students"
#
# Approach 2: same behaviour, but two values live on the CLASS, not on each object:
#   PASS_MARK = 50     the default pass mark every Gradebook shares
#   created = 0        how many Gradebook objects have been built (bump it in __init__)
# Gradebook(course, pass_mark=None): when pass_mark is None the book uses the shared
# class value; when a number is given, store it on THAT object only (self.PASS_MARK = ...),
# which hides the class value for that one book. passed() always reads self.PASS_MARK.
# So: Gradebook.PASS_MARK = 70 changes every book that has no pass_mark of its own, and a
# book built with pass_mark=40 keeps 40.
#
# What this problem teaches (the facts to get right):
#   - A class is the blueprint (an abstraction of one kind of thing: its data and behaviour);
#     an object is one instance built from it. Gradebook("Math") and Gradebook("Art") are two objects.
#   - self is the object the method was called on, NOT the class: book.add_score(...) means
#     Gradebook.add_score(book, ...). Use self.x to reach that object's data and self.method()
#     to call another method of the same object.
#   - __init__ initializes the new object (it runs right after the object is created; without
#     one, Python uses the empty __init__ from object). Attributes set with self.x = ... belong to one object.
#   - A class attribute is written in the class body and shared; lookup goes object first, then class.
#   - @staticmethod has no self and no cls (a plain function that lives in the class) and works
#     through the class or an object. @classmethod gets cls, the class it was called on
#     (a subclass if called on a subclass); use it for alternative constructors.
#
# Idea: TODO
# Time: TODO | Space: TODO


# ===========================================================================
# WHAT TO WRITE  (everything below is yours to write: this file starts empty)
# ===========================================================================
# Run your tests with:  pytest 01-object-oriented-python/class-basics-gradebook -v
# (the test file looks for a class named Gradebook in this file)
#
# class Gradebook
#
#   Input checks (write them yourself, as @staticmethod helpers if you like):
#     - course:   not a str -> TypeError; empty / only spaces -> ValueError
#     - pass_mark: bool or not int/float -> TypeError; outside 0..100 -> ValueError
#     - student:  not a str -> TypeError; empty / only spaces -> ValueError
#     - score:    bool or not int/float -> TypeError; outside 0..100 -> ValueError
#     Do all checks BEFORE you change anything, so a bad call leaves the book untouched.
#
#   __init__(self, course, pass_mark=...)
#       check the arguments, then store them on self, plus an empty dict that maps
#       student -> list of that student's scores.
#
#   add_score(self, student, score)
#       check student and score, then append the score to the student's list
#       (create the list the first time that student appears).
#
#   average(self, student)
#       unknown student -> KeyError. Otherwise sum(scores) / len(scores).
#
#   passed(self, student)
#       return True when the student's average is >= the pass mark.
#       Get the average by CALLING self.average(student) (do not redo the maths).
#
#   students(self)
#       the student names sorted A to Z, as a NEW list each call.
#
#   __len__(self)
#       number of students.
#
#   __repr__(self)
#       Gradebook('Math', students=2)         (use !r for the course)
#
#   __str__(self)
#       "Math: 2 students", but "Math: 1 student" when there is exactly one.
#
#   letter_grade(score)     -> @staticmethod (no self, no cls)
#       check the score, then: 90+ "A", 80+ "B", 70+ "C", 60+ "D", otherwise "F".
#
#   from_dict(cls, course, scores, pass_mark=...)     -> @classmethod
#       scores is {student: [score, ...]}. Not a dict -> TypeError. Build the book with
#       cls(...) (NOT Gradebook(...)), call add_score for every score, return the book.
#       A student whose list is empty is simply never added.
#
#   Approach 2 specifics (class attributes):
#     - In the class body (outside any method) write:  PASS_MARK = 50  and  created = 0
#     - __init__(self, course, pass_mark=None): when pass_mark is None do NOT set anything
#       (the object then reads the shared class PASS_MARK); when a number is given, validate it
#       and store it on THIS object as self.PASS_MARK (it hides the class value for this book).
#     - __init__ also adds 1 to the class counter created (so every new book counts).
#     - passed() compares the average with self.PASS_MARK.
#     - from_dict's pass_mark defaults to None as well.

# ===========================================================================
# At the very bottom, add an  if __name__ == "__main__":  block that builds a small
# example and prints the results (see the example in the problem statement above).
# ===========================================================================
