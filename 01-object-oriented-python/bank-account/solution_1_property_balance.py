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


class InsufficientFundsError(Exception):
    """Raised when a withdrawal is larger than the balance."""


class BankAccount:
    def __init__(self, owner: str, balance: float = 0) -> None:
        """Open an account (keep the owner and the starting balance in private attributes)."""
        self._validate_owner(owner)
        self._validate_start_balance(balance)
        raise NotImplementedError

    @property
    def owner(self) -> str:
        """The account owner (read-only)."""
        raise NotImplementedError

    @property
    def balance(self) -> float:
        """The current balance (read-only: there is no setter)."""
        raise NotImplementedError

    def deposit(self, amount: float) -> float:
        """Add money and return the new balance.

        Raises:
            TypeError / ValueError: bad amount.
        """
        self._validate_amount(amount)
        raise NotImplementedError

    def withdraw(self, amount: float) -> float:
        """Take money out and return the new balance.

        Raises:
            TypeError / ValueError: bad amount.
            InsufficientFundsError: amount is more than the balance (balance unchanged).
        """
        self._validate_amount(amount)
        raise NotImplementedError

    def __repr__(self) -> str:
        raise NotImplementedError

    @staticmethod
    def _validate_owner(owner: str) -> None:
        if not isinstance(owner, str):
            raise TypeError(f"owner must be a str, got {type(owner).__name__}")
        if not owner.strip():
            raise ValueError("owner must not be empty")

    @staticmethod
    def _validate_amount(amount: float, name: str = "amount") -> None:
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError(f"{name} must be a number, got {type(amount).__name__}")
        if amount <= 0:
            raise ValueError(f"{name} must be above 0, got {amount}")

    @staticmethod
    def _validate_start_balance(balance: float) -> None:
        if isinstance(balance, bool) or not isinstance(balance, (int, float)):
            raise TypeError(f"balance must be a number, got {type(balance).__name__}")
        if balance < 0:
            raise ValueError(f"balance must not be negative, got {balance}")


if __name__ == "__main__":
    acct = BankAccount("Asha", 100)
    print(acct.deposit(50))      # 150
    print(acct.withdraw(30))     # 120
    print(acct.balance)          # 120
    print(repr(acct))            # BankAccount(owner='Asha', balance=120)
    try:
        acct.withdraw(500)
    except InsufficientFundsError as error:
        print("refused:", error)
    print(acct.balance)          # 120
