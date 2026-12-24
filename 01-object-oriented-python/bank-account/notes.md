# Bank Account

**Topic:** Object-Oriented Python · **Difficulty:** Easy · OOP problem (no LeetCode page) · Roadmap #2

## Problem
Build a class `BankAccount(owner, balance=0)` and a custom exception `InsufficientFundsError`. `owner` and `balance` are read-only properties; `deposit(amount)` and `withdraw(amount)` return the NEW balance; `repr(acct)` is `BankAccount(owner='Asha', balance=100)`.

Example: `acct = BankAccount("Asha", 100)`; `acct.deposit(50)` → `150`; `acct.withdraw(30)` → `120`; `acct.balance` → `120`; `acct.withdraw(500)` raises `InsufficientFundsError` and the balance stays `120`.

Rules: `owner` must be a non-empty string (`TypeError` / `ValueError`); the starting balance is an `int` or `float`, 0 or more (`bool` is not a number); an amount must be a number above 0; taking out exactly the whole balance is allowed; `acct.balance = 5` raises `AttributeError`; a bad call changes nothing.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | Private balance with a read-only `@property` (Day 28) | O(1) per operation | O(1) per account |
| 2 | Custom exception with data, plus a transaction history (not done yet) | O(1) per operation | O(t) for t transactions |

### 1. Private balance with a read-only `@property`
_Idea:_ The data lives in private attributes `self._owner` and `self._balance` (leading underscore: "internal, do not touch from outside"). Two `@property` getters, with no setter, let callers read them but not assign to them. The only code that changes `_balance` is `deposit()` and `withdraw()`, and each one validates the amount first, so a bad call leaves the account untouched. `InsufficientFundsError` is a subclass of `Exception` raised by `withdraw()` when the amount is more than the balance.

**Complexity:** every method does a fixed number of comparisons and one addition or subtraction: O(1) time. An account holds two values: O(1) space.

#### Code walkthrough: Approach 1

| Element | What it does |
|---|---|
| `class InsufficientFundsError(Exception):` | A custom exception. The parentheses mean **inheritance**: it is a subclass of `Exception`, so it can be raised, caught with `except`, and carries a message and a traceback without any more code. The docstring is the whole body. |
| `class BankAccount:` | The blueprint. `BankAccount("Asha", 100)` builds one object; each object has its own `_owner` and `_balance`. |
| `def __init__(self, owner, balance=0)` | Runs when the object is created. `balance=0` is a default value, so `BankAccount("Asha")` starts at 0. `self` is the new object. |
| `owner: str`, `balance: float = 0`, `-> None` | Type hints and a default value: documentation only, Python does not enforce the hints. |
| `self._validate_owner(owner)` | Calls a static helper through `self`. It runs first, so a bad argument stops the constructor before anything is stored. |
| `self._owner = owner` | An attribute stored ON the object: it stays after `__init__` ends, while the parameter `owner` disappears. The underscore marks it as internal; Python does not enforce that. |
| `@property` | Turns the method below it into something you read like an attribute, without parentheses: `acct.owner` runs `owner(acct)`. |
| `def owner(self): return self._owner` | The getter. It returns the private attribute, not `self.owner` (that would call the property again, forever). |
| no setter | A property with only a getter is read-only: `acct.balance = 5` raises `AttributeError` by itself. This is also why `__init__` writes `self._balance`: `self.balance = ...` would go through the property and fail. |
| `self._validate_amount(amount)` | Checks the amount BEFORE any change (validate first, change second). |
| `self._balance += amount` | Adds to the stored value; `x += y` means `x = x + y`. `deposit` and `withdraw` are the only methods allowed to write `_balance`. |
| `return self._balance` | Returns the NEW balance, as the rules require. |
| `if amount > self._balance:` | The refusal test: `>` and not `>=`, so taking out exactly the whole balance is allowed and leaves 0. |
| `raise InsufficientFundsError(f"cannot withdraw {amount}, balance is {self._balance}")` | `raise` stops the method and sends the exception to the caller. The f-string puts the two values into the message. Nothing was changed before this line. |
| `def __repr__(self)` | A dunder method: Python calls it for `repr(acct)` and for `print(acct)` when there is no `__str__`. |
| `f"BankAccount(owner={self._owner!r}, balance={self._balance})"` | `!r` formats the value with `repr()`, so the string keeps its quotes: `owner='Asha'`. The balance is printed as it is. |
| `@staticmethod` | The method takes neither `self` nor `cls`; it only uses its arguments, so it is a plain function stored in the class. Without the decorator, `self._validate_amount(x)` would pass `self` as the first argument and raise `TypeError`. |
| `isinstance(owner, str)` | `True` when the value is a string. `not isinstance(...)` therefore catches `5`, `None`, a list. |
| `isinstance(balance, bool) or not isinstance(balance, (int, float))` | `bool` is a subclass of `int`, so `isinstance(True, int)` is `True`; the `bool` check comes first to reject it. A tuple of types means "either one". |
| `owner.strip()` | Removes spaces at both ends; an empty result is falsy, so `not owner.strip()` catches `""` and `"   "`. |
| `raise TypeError(...)` / `raise ValueError(...)` | `TypeError`: wrong kind of value; `ValueError`: right kind, bad value (negative, empty, zero). |
| `type(owner).__name__` | The class name of the value (`"int"`, `"NoneType"`), used in the error message. |
| `if __name__ == '__main__':` | The demo runs only when the file is run directly, not when pytest imports it. |

**Trace for `acct = BankAccount("Asha", 100)` then `acct.withdraw(30)` and `acct.withdraw(500)`:** `__init__` validates both arguments, stores `_owner = "Asha"` and `_balance = 100`. `withdraw(30)`: the amount is valid; `30 > 100` is false; `_balance` becomes `70`; `70` is returned. `withdraw(500)`: valid; `500 > 70` is true; `InsufficientFundsError("cannot withdraw 500, balance is 70")` is raised before any change, so `acct.balance` is still `70`.

**Tests:** passes all 42 tests in `test_bank_account.py` for this approach (the 7 approach-2 only tests are skipped). The demo prints `BankAccount(owner='atharva', balance=10000)`, the owner, the balance, then `20000`, `15000`, `15000`, `Error: cannot withdraw 20000, balance is 15000` and `15000`.

Review notes:
- Complete and correct: every class, property, static helper and the demo block from the starter is there, and every check runs before any change, so a refused or bad call never leaves the account half-updated.
- The explanation in the comments of why a getter must return `self._balance` and not `self.balance`, and of how `@property`, `@x.setter` and `@x.deleter` fit together, is the key fact of this approach.
- The error message in `withdraw` says `cannot withdraw 20000, balance is 15000`; approach 2 will carry the same numbers as data (`.requested`, `.balance`, `.shortfall`) so callers do not have to parse text.
- A bad amount is checked before the balance test, so `withdraw(-5)` on an empty account raises `ValueError`, not `InsufficientFundsError`.
- Floats work, but `0.1 + 0.2` style rounding applies to money; real systems use `decimal.Decimal` or integer cents.

## Mistakes / edge cases
- Returning `self.balance` from the `balance` getter calls the property again and recurses forever; return the private `self._balance`.
- Writing `self.balance = balance` in `__init__` raises `AttributeError`, because the property has no setter; write `self._balance`.
- `isinstance(True, int)` is `True`: without the extra `bool` check, `deposit(True)` would add 1.
- Validating AFTER the change would leave the account modified when the check fails; every check goes first.
- `amount >= self._balance` would refuse taking out the whole balance; the rule needs `>`.
- Forgetting `@staticmethod` on a helper that has no `self` makes `self._validate_amount(x)` pass `self` as the first argument.
- Using `!r` for the owner matters: without it the repr shows `owner=Asha` instead of `owner='Asha'`.

## Key takeaway
Encapsulation means the class owns its data: the money sits in a private attribute, a getter-only `@property` makes it readable but not assignable, and the only ways to change it are methods that validate first. A custom exception is a class that inherits from `Exception`, which gives it everything an error needs for free.
