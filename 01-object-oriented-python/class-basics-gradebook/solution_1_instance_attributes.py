"""
Class Basics: Gradebook | Approach 1: Instance attributes only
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
  students() -> list[str]             student names A to Z, a NEW list on every call
  len(book)                           number of students that have at least one score
  repr(book)                          Gradebook('Math', students=2)
  str(book)                           "Math: 2 students"   (singular: "Math: 1 student")
  Gradebook.letter_grade(score) -> str      @staticmethod: "A" for 90 and up, "B" for 80 and up,
                                            "C" 70+, "D" 60+, otherwise "F". Same score rules
                                            as add_score. Works on the class AND on an object.
  Gradebook.from_dict(course, score_by_student, pass_mark=...) -> Gradebook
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

Idea: Everything lives on the object. __init__ validates course and pass_mark, stores them as self.course and self.pass_mark and creates an empty dict self._score_by_student (student name -> list of that student's scores). 
add_score validates first, then appends the score (creating the list the first time). average is sum / len and raises KeyError for an unknown student; passed calls self.average and compares it with self.pass_mark. students() returns sorted() of the dict's keys (a new list), 
and __len__, __repr__ and __str__ are built on the dict. letter_grade is a @staticmethod that validates the score and walks an if/elif ladder; from_dict is a @classmethod that builds the book with cls(...) and add_score, so a subclass gets a subclass back.
Time: add_score and len O(1); average and passed O(m) for the m scores of that student; students O(s log s) for s students; from_dict O(total scores) | Space: O(total scores)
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
#    Types of methods covered in this problem:
#
#    a) Instance method
#       - First parameter is self; reads and changes one object's data.
#       - Called on an object: book.add_score("Asha", 80)
#       - Here: add_score, average, passed, students
#
#    b) Dunder / magic method (double underscores before and after the name)
#       - Python calls it for you when you use built-in syntax on the object.
#       - Not called directly: len(book) runs __len__, repr(book) runs __repr__,
#         str(book) / print(book) runs __str__, Gradebook("Math") runs __init__.
#       - Here: __init__, __len__, __repr__, __str__
#
#    c) Static method (@staticmethod)
#       - No self and no cls; a plain function that lives in the class.
#       - Called on the class or an object: Gradebook.letter_grade(92) or book.letter_grade(92)
#       - Here: letter_grade, _validate_course, _validate_pass_mark,
#         _validate_student, _validate_score
#
#    d) Class method (@classmethod)
#       - First parameter is cls: the class it was called on (a subclass if called on a subclass).
#       - Mostly used as an alternative constructor: it builds and returns an object with cls(...).
#       - returns an object, an instance of the class
#       - Called on the class: Gradebook.from_dict("Math", {"Asha": [80, 50]})
#       - Here: from_dict
#    Use a class method when the job is "make an object from something else".
#    Use __init__ for the basic construction, an instance method for work on an existing object,
#    and a static method for a helper that needs neither the object nor the class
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
# 6. Argument vs Parameter vs Attribute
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
#        def add_score(self, student_name, score):
#                            ^        ^
#                            parameters (names that receive "Asha" and 80)
#            self._score_by_student[student_name].append(score)
#            # student_name and score are only used here, then they disappear.
#            # The data that stays is the attribute self._score_by_student, which now holds the score.
#
#    Key points:
#      - An argument does NOT become an attribute by itself. It only does if the
#        method assigns it: self.x = x. Otherwise it is lost when the call ends.
#      - A parameter gives you an attribute only if you store it on the object (self.x = x).
#      - Parameters live for one call. Attributes live as long as the object.
#      - Attribute: belongs to the object
#           1. Class Attribute: Created directly under class
#           2. Instance Attribute: Any self.x = x, usually part of __init__() method
#           3. A method can use both, class and instance attribute on self
#           4. A method can also create an attribute: by assigning to self
#      - Parameters are used by their bare name (course). Attributes use the dot
#        (self.course inside a method, book.course outside).
#      - self is also a parameter: Python fills it in with the object for you.


# ===========================================================================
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
    # __init__ sets up the new object
    # __init__(course, pass_mark=...) -- first parameter is self
    # Check course and pass_mark (default pass_mark is 50), then store them on self
    # (self.course, self.pass_mark) plus an empty dict that maps student_name -> list of scores.
    def __init__(self, course: str, pass_mark: float = 50) -> None:
        # sets up a new gradebook: validates course and pass_mark, then stores them with an empty scores dict
        # value of pass_mark is initialized to 50
        # while creating an obj of class Gradebook; book = Gradebook("Math"); it is not necessary to pass the value as it is initialized

        # validate the values for course and pass_marks
        self._validate_course(course)
        self._validate_pass_mark(pass_mark)

        # create attributes (copy each parameter's value onto the object)
        self.course = course
        self.pass_mark = pass_mark

        # creating an empty container that is required for the upcoming methods
        # this is not a parameter of __init__ method
        # _score_by_student variable is internal: for use inside the class
        self._score_by_student = {}

    # add_score(student_name, score)
    # Check student_name and score, then append the score to that student's list
    # (create the list the first time the student appears).
    def add_score(self, student_name: str, score: float) -> None:
        # methods stores the student's name and score

        # validate the parameters for add_score() method:
        self._validate_student(student_name)
        self._validate_score(score)

        # _score_by_student:
        # key: student_name
        # value: list[score]

        # check if the student already exists in _score_by_student dict
        if student_name not in self._score_by_student:
            # when adding the student_name for the first time; create a empty list to store the scores
            # following statement create a list as the value for each key
            self._score_by_student[student_name] = []

        # if the student_name already exists, append the score in the list
        # add this score to the student's list
        self._score_by_student[student_name].append(score)

    # average(student_name)
    # Unknown student -> KeyError. Otherwise sum(scores) / len(scores).
    def average(self, student_name: str) -> float:
        # method calculates the average score of one student

        # validate the student_name
        self._validate_student(student_name)

        # Unknown student -> KeyError
        if student_name not in self._score_by_student:
            raise KeyError(f"unknown student: {student_name!r}")    # With !r, strings keep their quote marks

        # calculate average score for one student
        scores = self._score_by_student[student_name]
        return sum(scores) / len(scores)                            # sum of all the values in the list / count of values in list

    # passed(student_name)
    # True when the student's average is >= the pass mark. Get the average by CALLING
    # self.average(student_name); do not redo the maths here.
    def passed(self, student_name: str) -> bool:
        # method checks if avg of the student is >= pass_mark and returns T or F

        # average() validates student_name and raises KeyError for an unknown student
        average = self.average(student_name)                # calculate logic calling average method

        # check if average of student >= pass_mark
        return average >= self.pass_mark

    # students()
    # The student names sorted A to Z, as a NEW list on every call.
    def students(self) -> list[str]:                        # only parameter will be self; which will refer to the obj
        # method returns a sorted() list of all the student names

        return sorted(self._score_by_student.keys())        # sorted() returns a new list without updating original dict

    # dunder/ magic method: dunder - short form for double underscores
    # You normally don't call them yourself -> Python calls them when you use certain syntax or built-in functions on your object

    # __len__()
    # Number of students.
    def __len__(self) -> int:
        # method returns the len of _score_by_student dict
        return len(self._score_by_student)

    # __repr__()
    # Gradebook('Math', students=2)   (use !r for the course)
    def __repr__(self) -> str:
        # __repr__() method returns a string (developer's view): Course Name, count of students for that course
        # f-string (f""") is an expression that produces a string
        return f"Gradebook({self.course!r}, students={len(self)})"
        # len(self) makes Python look for __len__ on the obj -> runs __len__() -> returns len(self._score_by_student)

    # __str__()
    # "Math: 2 students", but "Math: 1 student" when there is exactly one.
    def __str__(self) -> str:
        # returns the friendly text (human readable text), e.g. 'Math: 2 students' (singular 'Math: 1 student')
        count = len(self)       # calls __len__() method -> count of students
        word = "student" if count == 1 else "students"
        return f"{self.course}: {count} {word}"


    # letter_grade(score) -- a STATIC method: decorate it with @staticmethod, no self, no cls.
    # Check the score, then: 90+ "A", 80+ "B", 70+ "C", 60+ "D", otherwise "F".
    @staticmethod
    def letter_grade(score: float) -> str:
        
        # validate:
        Gradebook._validate_score(score)
        
        # returns the letter grade (A to F) for one score
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        # otherwise
        return "F"

    # from_dict(course, scores, pass_mark=...) -- a CLASS method: decorate it with @classmethod,
    # first parameter is cls -> mostly used as an alternate constructor
    # scores is {student_name: [score, ...]}. Not a dict -> TypeError. Build the book with cls(...)
    # (NOT Gradebook(...)), call add_score for every score, and return the book. A student whose
    # list is empty is simply never added.
    @classmethod
    def from_dict(cls, course: str, score_by_student: dict[str, list[float]], pass_mark: float = 50) -> "Gradebook":
        # alternative constructor: builds a Gradebook from a {student_name: [scores]} dict
        # method will contain mostly the same parameters as __init__() along with the dict which stores the student_name and score
        # returns an object

        # Type check for score_by_student:
        if not isinstance(score_by_student, dict):
            raise TypeError(f"score_by_student must be a dictionary, got {type(score_by_student).__name__}")

        # cls - Gradebook class; function call: Gradebook.from_dict()
        # python passes the class Gradebook as the first argument: cls = Gradebook

        # following creates the book through __init__() -> course and pass_mark get validated
        # alternate constructor
        book = cls(course, pass_mark)

        # key = student_name, value = score_list
        for student_name, score_list in score_by_student.items():
            for score in score_list:
                book.add_score(student_name, score)          # reused add_score - validation included
        return book

    # _validate_course(course) -- a STATIC method: decorate it with @staticmethod, no self.
    # Not a str -> raise TypeError. Empty or only spaces -> raise ValueError. Otherwise do nothing.
    @staticmethod
    def _validate_course(course: str) -> None:
        # raises TypeError if course is not a str, ValueError if it is empty or only spaces
        if not isinstance(course, str):
            raise TypeError(f"course must be a string, got {type(course).__name__}")
        if not course.strip():              # check course after stripping white spaces around the value
            raise ValueError("course must not be empty")

    # _validate_pass_mark(pass_mark) -- a STATIC method (@staticmethod).
    # A bool, or not an int/float -> TypeError. Outside 0..100 -> ValueError. Otherwise do nothing.
    @staticmethod
    def _validate_pass_mark(pass_mark: float) -> None:
        # raises TypeError if pass_mark is not a number (or is a bool), ValueError if outside 0..100
        # checks for bool; Gradebook("Math", True) -> can get through as boolean is a subclass of int
        if isinstance(pass_mark, bool) or not isinstance(pass_mark, (float, int)):
            raise TypeError(f"pass_mark must be a number, got {type(pass_mark).__name__}")
        if not 0 <= pass_mark <= 100:
            raise ValueError(f"pass_mark must be between 0 and 100, got {pass_mark}")

    # _validate_student(student_name) -- a STATIC method (@staticmethod).
    # Not a str -> TypeError. Empty or only spaces -> ValueError. Otherwise do nothing.
    @staticmethod
    def _validate_student(student_name: str) -> None:
        # raises TypeError if student_name is not a str, ValueError if it is empty or only spaces
        if not isinstance(student_name, str):
            raise TypeError(f"student_name must be a string, got {type(student_name).__name__}")
        if not student_name.strip():
            raise ValueError("student_name must not be empty")

    # _validate_score(score) -- a STATIC method (@staticmethod).
    # A bool, or not an int/float -> TypeError. Outside 0..100 -> ValueError. Otherwise do nothing.
    # letter_grade (also static) can call it as Gradebook._validate_score(score).
    @staticmethod
    def _validate_score(score: float) -> None:
        # raises TypeError if score is not a number (or is a bool), ValueError if outside 0..100
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise TypeError(f"score must be a number, got {type(score).__name__}")
        if not 0 <= score <= 100:
            raise ValueError(f"score must be between 0 and 100, got {score}")

# ===========================================================================
# Quick demo: run this file directly and compare each printed line with the comment.
# ===========================================================================
if __name__ == "__main__":
    # ---- objects that are created -------------------------------------------
    print("--- creating objects ---")
    math = Gradebook("Math", pass_mark=60)
    art = Gradebook("Art")                      # default pass_mark = 50
    empty = Gradebook("Music")                  # no scores yet

    print("math :", repr(math), "| course =", math.course, "| pass_mark =", math.pass_mark)
    # math : Gradebook('Math', students=0) | course = Math | pass_mark = 60
    print("art  :", repr(art), "| course =", art.course, "| pass_mark =", art.pass_mark)
    # art  : Gradebook('Art', students=0) | course = Art | pass_mark = 50
    print("empty:", repr(empty), "| course =", empty.course, "| pass_mark =", empty.pass_mark)
    # empty: Gradebook('Music', students=0) | course = Music | pass_mark = 50
    print("math is art?", math is art)          # False: two separate objects
    print("same scores dict?", math._score_by_student is art._score_by_student)   # False
    print("math scores dict:", math._score_by_student)    # {}  (empty to begin with)

    # ---- data that is added: add_score (instance method) --------------------
    print("\n--- add_score ---")
    print("add_score returns:", math.add_score("Asha", 80))   # None: it changes the book, returns nothing
    print("after Asha 80  ->", math._score_by_student)         # {'Asha': [80]}
    math.add_score("Asha", 50)                  # a second score for the same student
    print("after Asha 50  ->", math._score_by_student)         # {'Asha': [80, 50]}
    math.add_score("Ben", 40)
    print("after Ben 40   ->", math._score_by_student)         # {'Asha': [80, 50], 'Ben': [40]}
    art.add_score("Ben", 95)                    # same name, different book
    art.add_score("Cy", 72.5)                   # a float score
    print("art scores     ->", art._score_by_student)          # {'Ben': [95], 'Cy': [72.5]}
    print("math scores    ->", math._score_by_student)         # unchanged by what happened in art
    print("empty scores   ->", empty._score_by_student)        # {}

    # bad input: raises an error and records nothing
    try:
        math.add_score("Dan", 500)              # score above 100
    except ValueError as error:
        print("bad score      ->", error)                      # score must be between 0 and 100, got 500
    print("math scores    ->", math._score_by_student)         # still no Dan

    # ---- average ------------------------------------------------------------
    print("\n--- average ---")
    print(math.average("Asha"))                 # 65.0
    print(math.average("Ben"))                  # 40.0
    print(art.average("Ben"))                   # 95.0
    print(art.average("Cy"))                    # 72.5

    # ---- passed -------------------------------------------------------------
    print("\n--- passed ---")
    print(math.passed("Asha"))                  # True  (65.0 >= 60)
    print(math.passed("Ben"))                   # False (40.0 < 60)
    print(art.passed("Cy"))                     # True  (72.5 >= 50)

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
    physics = Gradebook.from_dict("Physics", {"Asha": [90, 70], "Cy": [60], "Dan": []}, pass_mark=65)
    print(repr(physics))                        # Gradebook('Physics', students=2)
    print(physics._score_by_student)            # {'Asha': [90, 70], 'Cy': [60]}  (Dan has no scores, so not added)
    print(physics)                              # Physics: 2 students
    print(physics.average("Asha"))              # 80.0
    print(physics.passed("Cy"))                 # False (60.0 < 65)
