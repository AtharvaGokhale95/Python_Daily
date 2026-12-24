"""
Bank Account | Approach 1: Private balance with @property
Topic: Object-Oriented Python | Difficulty: Easy
No LeetCode page (OOP problem, roadmap #2).

Build a class BankAccount and a custom exception InsufficientFundsError.

BankAccount(owner, balance=0)
    owner    non-empty str (TypeError if not a str, ValueError if empty or only spaces)
    balance  starting balance: int or float, 0 or more (TypeError if not a number or a
            bool, ValueError if negative)
account.owner      read-only property
account.balance    read-only property: `account.balance = 5` must raise AttributeError
deposit(amount) -> new balance        amount must be a number above 0
withdraw(amount) -> new balance       amount must be a number above 0; taking out exactly
                                    the whole balance is allowed
    Bad amount: TypeError if not a number (bool is NOT a number), ValueError if 0 or less.
    withdraw of more than the balance -> raise InsufficientFundsError and leave the
    balance unchanged.
repr(account)      BankAccount(owner='Asha', balance=100)

Example:
    acct = BankAccount("Asha", 100)
    acct.deposit(50) -> 150       acct.withdraw(30) -> 120       acct.balance -> 120
    acct.withdraw(500) -> raises InsufficientFundsError, balance is still 120

Approach 1: keep the money in a private attribute self._balance (the leading underscore
means "internal, do not touch from outside") and expose it through a read-only @property
named balance (a property with a getter and NO setter). InsufficientFundsError is a plain
subclass of Exception: `class InsufficientFundsError(Exception): pass` is enough. Every
change to the balance goes through deposit() and withdraw(), so the rules cannot be skipped.

Idea: Store the owner and the money in private attributes (`self._owner`, `self._balance`) and expose them through read-only `@property` getters, so `acct.balance = 5` raises `AttributeError`. The only code that changes `_balance` is `deposit()` and `withdraw()`; each one validates the amount first (static `_validate_*` helpers), then changes the balance and returns the new value. `withdraw()` raises the custom `InsufficientFundsError(Exception)` when the amount is more than the balance and leaves the balance untouched.
Time: O(1) per operation | Space: O(1) per account
"""
# Notes:
#   1. Class and object
#       1. class = blueprint; object (instance) = one thing built from it, with its own data
#       2. __init__: runs automatically when the object is created, sets the starting state
#       3. self: the object itself; Python passes it in as the first parameter of every method
#       4. self._owner = owner
#           1. left side: an attribute stored ON the object -> it lives on after __init__ ends
#           2. right side: the parameter -> it disappears when __init__ ends
#   2. Private attributes and encapsulation
#       1. leading underscore (self._balance) = "internal, don't touch from outside"
#       2. it is a naming convention, Python does not enforce it
#       3. encapsulation: the class owns its data and controls how it changes
#       4. here only deposit() and withdraw() change _balance, so the rules cannot be skipped
#       5. double underscore (self.__x) = name mangling; rarely needed, not used here
#   3. @property: Why use properties at all
#       1. Control: you decide who can read, who can write, and what's checked on assignment.
#       2. Flexibility: you can start with a plain attribute and later turn it into a property without changing the code that uses acct.balance
#       3. Computed values: a property can calculate on the fly, such as circle.area, without storing it.
#   4. Roles: There are three roles, and property is the object that ties them together
#       1. getter:
#           1. getter must be defined first
#           2. read: acct.balance
#           3. decorator: @property
#       2. setter:
#           1. setter is optional - A setter runs when someone assigns to the property
#           2. assign: acct.balance = x
#           3. decorator: @balance.setter
#       3. deleter: (rare)
#           1. del acct.balance
#           2. decorator: @balance.deleter
#   5. How property, getter and setter are linked
#       1. @property is shorthand for balance = property(balance)
#           1. wraps the getter in a property object that holds fget, fset, fdel
#           2. the property object lives on the CLASS under the name balance
#       2. @balance.setter returns a NEW property = same getter + the setter, and rebinds the name
#           1. so the getter comes first, and the setter reuses the SAME name
#       3. what Python does on access:
#           1. acct.balance      -> fget(acct)
#           2. acct.balance = x  -> fset(acct, x)
#       4. the property is only the doorway; the real data lives in _balance
#           1. a getter that returns self.balance would call itself forever
#   6. Read-only property
#       1. getter only, no setter -> acct.balance = 5 raises AttributeError by itself
#       2. so __init__ must write self._balance, not self.balance (that goes through the property and fails)
#   7. Validation and exceptions
#       1. validate FIRST, change SECOND -> a bad call leaves the object untouched
#       2. TypeError: wrong kind of value (str, None, bool)
#       3. ValueError: right type, bad value (negative, empty)
#       4. bool is a subclass of int: isinstance(True, int) is True -> check isinstance(x, bool) explicitly
#       5. custom exception: class InsufficientFundsError(Exception): pass
#   8. @staticmethod
#       1. no self; does not use object data; a plain function grouped inside the class
#       2. leading underscore = internal helper (_validate_owner)
#       3. without the decorator, self._validate_amount(x) passes self as the first argument -> TypeError
#   9. __repr__ and __main__
#       1. __repr__: how the object prints; !r shows a str with quotes -> BankAccount(owner='Asha', balance=100)
#       2. if __name__ == "__main__": runs only when the file is run directly, not when imported (e.g. by pytest)

# ===========================================================================
# YOUR CODE GOES BELOW. Each comment says what the function below it must do.
# Add the parameters, base classes, decorators and the body yourself. (`pass` is only there so
# the file is valid Python; replace it.) Test with: pytest 01-object-oriented-python/bank-account -v
# ===========================================================================
# Input checks: write them in the _validate_* static methods at the bottom of the class:
#   owner: not a str -> TypeError; empty / only spaces -> ValueError
#   starting balance: bool or not int/float -> TypeError; negative -> ValueError
#   amount (deposit and withdraw): bool or not int/float -> TypeError; 0 or less -> ValueError
# Do every check BEFORE you change anything, so a bad call leaves the account untouched.


# InsufficientFundsError
# A custom exception: a subclass of Exception. Raised by withdraw when the amount is more than the balance
# A docstring is enough, nothing else is needed in the class's body
# parantheses here means inheritance -> InsufficientfundsError is a subclass of Exception
# It gets everything built in, including a message, a traceback, and the ability to be raised and caught
class InsufficientFundsError(Exception):
    """Raised when a withdrawal is more than the available balance."""

# The test file looks for a class named BankAccount.
class BankAccount:
    # __init__(owner, balance=0) -- first parameter is self
    # Check the arguments, then keep them in PRIVATE attributes (self._owner, self._balance).
    def __init__(self, owner: str, balance: float = 0) -> None:
        # validate the arguments:
        self._validate_owner(owner)
        self._validate_start_balance(balance)
        
        # keep the arguements in private attributes:
        # private attributes: internal, don't touch this from outside -> self._owner
        # Encapsulation: class owns this data and controls how it changes -> we cannot use acct._balance = - 100
        # private attributes can only be updated through class methods
        self._owner = owner
        self._balance = balance

    # owner -- a read-only PROPERTY (decorate with @property, no setter)
    # Return self._owner.
    # property is a method that you access like an attribute - without any parantheses
    # owner is a property -> acct.owner - real data stays in _owner
    
    # we do not want any line of code outside the class to update the value of the owner of the account apart from the class constructor itself
    # so in __init__() it is a private attribute
    # following property is used to just display/ read the value stored in _owner attribute
    # any property is READ-ONLY by default -> with only getter: acct.balance = 5 -> AttributeError: property 'balance' has no setter
    @property
    # this is read-only property- way to read the owner without able to change it
    def owner(self):
        return self._owner
    
    # setter is optional: A setter runs when someone assigns to the property, so you can validate on the way in
    # setter uses: @<property_name>.setter
    # @owner.setter
    # def owner(self, name):
    #     if not name.strip():
    #         raise ValueError("name must be a string")
    #     self._owner = name
    # # assignment to run the setter:
    # # acct.owner = "atharva"
            

    # balance -- a read-only PROPERTY (decorate with @property, no setter)
    # Return self._balance. With no setter, `acct.balance = 5` raises AttributeError by itself
    # this is again a read-only property - way to read the balance without able to change it
    @property
    def balance(self):
        return self._balance
    # calling the property:
    # acct.balance -> returns the balance provided as an arguement while creating the class

    # deposit(amount)
    # Check the amount, add it to the balance, return the NEW balance.
    def deposit(self, amount: float) -> float:
        # validate amount:
        self._validate_amount(amount)
        
        # this method updates the _balance -> one of 2 methods allowed to write to _balance attribute
        self._balance += amount
        
        # returns the updated balance
        return self._balance

    # withdraw(amount)
    # Check the amount. More than the balance -> raise InsufficientFundsError and change nothing.
    # Otherwise subtract it (taking out exactly the whole balance is allowed) and return the NEW balance.
    def withdraw(self, amount: float) -> float:
        # validate amount
        self._validate_amount(amount)
        
        # check if amount to withdraw is greater than the balance, if yes -> raise InsufficientFundsError 
        if amount > self._balance:
            # use the customer exception
            raise InsufficientFundsError(f"cannot withdraw {amount}, balance is {self._balance}")
        
        # when balance > amount:
        self._balance -= amount
        
        # return the updated balance:
        return self._balance

    # __repr__()
    # !r makes the f-string use repr() instead of str() to turn the value into text (developer view):
    #   1. str('atharva): atharva
    #   2. repr('atharva'): 'atharva'
    # BankAccount(owner='Asha', balance=100)   (use !r for the owner)
    def __repr__(self):
        return f"BankAccount(owner={self._owner!r}, balance={self._balance})"

    # _validate_owner(owner) -- a STATIC method: decorate it with @staticmethod, no self.
    # Not a str -> raise TypeError. Empty or only spaces -> raise ValueError. Otherwise do nothing.
    @staticmethod
    def _validate_owner(owner: str) -> None:
        if not isinstance(owner, str):
            raise TypeError(f"owner must be a string, got {type(owner).__name__}")
        if not owner.strip():
            raise ValueError("owner must not be empty")

    # _validate_start_balance(balance) -- a STATIC method (@staticmethod).
    # A bool, or not an int/float -> TypeError. Negative -> ValueError. Otherwise do nothing.
    @staticmethod
    def _validate_start_balance(balance: float) -> None:
        if isinstance(balance, bool) or not isinstance(balance, (int, float)):
            raise TypeError(f"balance must be a number, got {type(balance).__name__}")
        if balance < 0:
            raise ValueError("balance cannot be negative")

    # _validate_amount(amount) -- a STATIC method (@staticmethod); used by deposit AND withdraw.
    # A bool, or not an int/float -> TypeError. 0 or less -> ValueError. Otherwise do nothing.
    @staticmethod
    def _validate_amount(amount: float) -> None:
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError(f"amount must be a number, got {type(amount).__name__}")
        if amount <= 0:
            raise ValueError("amount cannot be 0 or negative")

# ===========================================================================
# At the very bottom, add an  if __name__ == "__main__":  block that builds a small
# example and prints the results (see the example in the problem statement above).
# ===========================================================================
# main guard/ script entry-point guard
if __name__ == '__main__':
    acct = BankAccount('atharva', 10000)        # create an object of class BankAccount
    print(acct)
    
    # printing the values of private attributes:
    print(acct.owner)
    print(acct.balance)
    
    # implement deposit, withdraw and then check the balance
    print(acct.deposit(10000))                  # added 10000 to the account
    print(acct.withdraw(5000))                  # withdraw 5000 when the balance = 20000
    print(acct.balance)
    
    # InsufficientFundsError                    # balance = 15000
    try:
        acct.withdraw(20000)
    except InsufficientFundsError as e:
        print("Error:", e)
    print(acct.balance)                         # balance should remain unchanged
    