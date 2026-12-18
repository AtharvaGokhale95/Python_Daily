"""Tests for every Bank Account solution and revisit. Run: pytest 01-object-oriented-python/bank-account -v

YOU write this file. Build an account with `acct = approach("Asha", 100)`. The custom
exception lives in the solution file: `approach.module.InsufficientFundsError`.
`approach.target` is the BankAccount class. Start with plain test_ functions and assert;
move to pytest.raises and @pytest.mark.parametrize when you're ready.
two-sum/test_two_sum.py shows the full layout.

Test plan (what to cover; you choose the exact amounts):
  Basics
    1. The example from the problem statement (deposit, withdraw, balance).
    2. Default starting balance is 0; owner returns the owner.
    3. deposit and withdraw return the NEW balance; floats work (use pytest.approx).
    4. Withdrawing exactly the whole balance works and leaves 0.
  Encapsulation
    5. `acct.balance = 5` raises AttributeError; so does `acct.owner = "x"`.
    6. Two accounts do not share a balance.
  Refused withdrawals
    7. Withdrawing more than the balance raises InsufficientFundsError and the balance is unchanged.
    8. It is a subclass of Exception (check with pytest.raises and issubclass).
  Text
    9. repr(acct) -> BankAccount(owner='Asha', balance=100).
  Bad inputs
   10. Bad owner: 5, None -> TypeError; "", "  " -> ValueError.
   11. Bad starting balance: "100", True -> TypeError; -1 -> ValueError.
   12. Bad amount for deposit AND withdraw: "10", None, True -> TypeError; 0, -5 -> ValueError.
       A bad amount must not change the balance.
  Approach 2 only (skip the test when `hasattr(approach.target, "history")` is False)
   13. InsufficientFundsError is also a ValueError; its .balance, .requested and .shortfall
       are right; str(error) mentions the requested amount and the shortfall.
   14. history lists successful transactions in order as ("deposit", n) / ("withdraw", n);
       the starting balance and refused withdrawals are not in it.
   15. Changing the list that history returns does not change the account's history.

When you're done, Claude runs your tests against deliberately buggy versions
of BankAccount to see which bugs they catch.
"""
import pytest

from helpers import classes

APPROACHES = classes(__file__, "BankAccount")

# TODO: your tests here
