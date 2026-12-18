# Bank Account | Approach 2: Custom exception with data, plus a transaction history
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
# Approach 2: everything from approach 1, plus two extras:
#   1. InsufficientFundsError now subclasses ValueError (so `except ValueError` also catches
#      it) and carries data: .balance (what the account had), .requested (what was asked for)
#      and .shortfall (requested - balance). Its message reads like
#      "cannot withdraw 150: balance is 100 (short by 50)". Build it in __init__ by calling
#      super().__init__(message).
#   2. account.history is a read-only property returning a COPY (a new list) of every
#      successful transaction as (kind, amount) tuples, kind being "deposit" or "withdraw",
#      in order. The starting balance is not a transaction and a refused withdrawal is not
#      recorded. Changing the returned list must not change the account.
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
#       subclass of ValueError (not Exception). __init__(self, balance, requested) stores
#       self.balance, self.requested and self.shortfall (= requested - balance), builds the
#       message  "cannot withdraw 150: balance is 100 (short by 50)"  and passes it to
#       super().__init__(message).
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
#       also start an empty list for the history (private, e.g. self._history).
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
#       also record ("withdraw", amount) in the history, but only when the withdrawal succeeds.
#       (deposit records ("deposit", amount) the same way.)
#
#   history (property, read-only)
#       return a COPY of the list (list(self._history)) so callers cannot change the account.
#
#   __repr__(self)
#       BankAccount(owner='Asha', balance=100)      (use !r for the owner)

# ===========================================================================
# At the very bottom, add an  if __name__ == "__main__":  block that builds a small
# example and prints the results (see the example in the problem statement above).
# ===========================================================================
