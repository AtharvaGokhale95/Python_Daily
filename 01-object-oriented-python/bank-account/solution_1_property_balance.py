# Bank Account | Approach 1: Private balance with @property
# Topic: Object-Oriented Python | Difficulty: Easy
# No LeetCode page (OOP problem, roadmap #2).
#
# Build a class BankAccount and a custom exception InsufficientFundsError.
#
#   BankAccount(owner, balance=0)
#       owner    non-empty str (TypeError if not a str, ValueError if empty or only spaces)
#       balance  starting balance: int or float, 0 or more (TypeError if not a number or a
#                bool, ValueError if negative)
#   account.owner      read-only property
#   account.balance    read-only property: `account.balance = 5` must raise AttributeError
#   deposit(amount) -> new balance        amount must be a number above 0
#   withdraw(amount) -> new balance       amount must be a number above 0; taking out exactly
#                                         the whole balance is allowed
#       Bad amount: TypeError if not a number (bool is NOT a number), ValueError if 0 or less.
#       withdraw of more than the balance -> raise InsufficientFundsError and leave the
#       balance unchanged.
#   repr(account)      BankAccount(owner='Asha', balance=100)
#
# Example:
#     acct = BankAccount("Asha", 100)
#     acct.deposit(50) -> 150       acct.withdraw(30) -> 120       acct.balance -> 120
#     acct.withdraw(500) -> raises InsufficientFundsError, balance is still 120
#
# Approach 1: keep the money in a private attribute self._balance (the leading underscore
# means "internal, do not touch from outside") and expose it through a read-only @property
# named balance (a property with a getter and NO setter). InsufficientFundsError is a plain
# subclass of Exception: `class InsufficientFundsError(Exception): pass` is enough. Every
# change to the balance goes through deposit() and withdraw(), so the rules cannot be skipped.
#
# Idea: TODO
# Time: TODO | Space: TODO


# ===========================================================================
# WHAT TO WRITE  (everything below is yours to write: this file starts empty)
# ===========================================================================
# Run your tests with:  pytest 01-object-oriented-python/bank-account -v
# (the test file looks for a class named BankAccount in this file)
#
# class InsufficientFundsError
#       a plain subclass of Exception with a docstring, nothing else is needed.
#
# class BankAccount
#
#   Input checks (write them yourself, as @staticmethod helpers if you like):
#     - owner:   not a str -> TypeError; empty / only spaces -> ValueError
#     - starting balance: bool or not int/float -> TypeError; negative -> ValueError
#     - amount (deposit and withdraw): bool or not int/float -> TypeError; 0 or less -> ValueError
#     Check BEFORE changing anything, so a bad call leaves the account untouched.
#
#   __init__(self, owner, balance=0)
#       check the arguments, then keep them in PRIVATE attributes (self._owner, self._balance).

#
#   owner (property, read-only)       return self._owner. No setter.
#   balance (property, read-only)     return self._balance. No setter, so `acct.balance = 5`
#                                     raises AttributeError by itself.
#
#   deposit(self, amount)
#       check the amount, add it to the balance, return the NEW balance.
#
#   withdraw(self, amount)
#       check the amount; more than the balance -> raise InsufficientFundsError and change
#       nothing; otherwise subtract it (taking out exactly the whole balance is allowed)
#       and return the NEW balance.

#
#   __repr__(self)
#       BankAccount(owner='Asha', balance=100)      (use !r for the owner)

# ===========================================================================
# At the very bottom, add an  if __name__ == "__main__":  block that builds a small
# example and prints the results (see the example in the problem statement above).
# ===========================================================================
