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

Idea: TODO
Time: TODO | Space: TODO
"""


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
# A custom exception: a subclass of Exception. Raised by withdraw when the amount is more than
# the balance. A docstring is enough, nothing else is needed.
class InsufficientFundsError:
    pass

# The test file looks for a class named BankAccount.
class BankAccount:
    # __init__(owner, balance=0) -- first parameter is self
    # Check the arguments, then keep them in PRIVATE attributes (self._owner, self._balance).
    def __init__():
        pass

    # owner -- a read-only PROPERTY (decorate with @property, no setter)
    # Return self._owner.
    def owner():
        pass

    # balance -- a read-only PROPERTY (decorate with @property, no setter)
    # Return self._balance. With no setter, `acct.balance = 5` raises AttributeError by itself.
    def balance():
        pass

    # deposit(amount)
    # Check the amount, add it to the balance, return the NEW balance.
    def deposit():
        pass

    # withdraw(amount)
    # Check the amount. More than the balance -> raise InsufficientFundsError and change nothing.
    # Otherwise subtract it (taking out exactly the whole balance is allowed) and return the
    # NEW balance.
    def withdraw():
        pass

    # __repr__()
    # BankAccount(owner='Asha', balance=100)   (use !r for the owner)
    def __repr__():
        pass

    # _validate_owner(owner) -- a STATIC method: decorate it with @staticmethod, no self.
    # Not a str -> raise TypeError. Empty or only spaces -> raise ValueError. Otherwise do nothing.
    def _validate_owner():
        pass

    # _validate_start_balance(balance) -- a STATIC method (@staticmethod).
    # A bool, or not an int/float -> TypeError. Negative -> ValueError. Otherwise do nothing.
    def _validate_start_balance():
        pass

    # _validate_amount(amount) -- a STATIC method (@staticmethod); used by deposit AND withdraw.
    # A bool, or not an int/float -> TypeError. 0 or less -> ValueError. Otherwise do nothing.
    def _validate_amount():
        pass

# ===========================================================================
# At the very bottom, add an  if __name__ == "__main__":  block that builds a small
# example and prints the results (see the example in the problem statement above).
# ===========================================================================
