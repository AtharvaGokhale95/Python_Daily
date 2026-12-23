"""Tests for every Bank Account solution and every revisit.

Run: pytest 01-object-oriented-python/bank-account -v
Only the revisits:  pytest 01-object-oriented-python/bank-account -k revisit -v

Build an account with `acct = approach("Asha", 100)`. The custom exception lives in the
solution (or revisit) file: `approach.module.InsufficientFundsError`. `approach.target` is
the BankAccount class. `classes(__file__, "BankAccount")` loads `class BankAccount` from
every solution_*.py and `BankAccount` / `BankAccount_<style>` from every
revisits/revisit_*.py (revisit 1, 2, 3 ... are picked up automatically). A class that is
not written yet (still a bare `def __init__():`) is skipped, so an unfinished starter does
not fail the run.

The tests marked "approach 2" need `history` and an InsufficientFundsError that is a
ValueError; they are skipped for a file whose BankAccount has no `history`.
"""
import pytest

from helpers import classes

APPROACHES = classes(__file__, "BankAccount")


def error_class(approach):
    return approach.module.InsufficientFundsError


def needs_history(approach):
    if not hasattr(approach.target, "history"):
        pytest.skip("approach 1 has no history")


# --- Basics -----------------------------------------------------------------

@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_example_from_the_problem(approach):
    acct = approach("Asha", 100)
    assert acct.deposit(50) == 150
    assert acct.withdraw(30) == 120
    assert acct.balance == 120
    with pytest.raises(error_class(approach)):
        acct.withdraw(500)
    assert acct.balance == 120


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_defaults_and_owner(approach):
    acct = approach("Asha")
    assert acct.balance == 0
    assert acct.owner == "Asha"
    assert approach("Ben", 25).owner == "Ben"


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_floats_work(approach):
    acct = approach("Asha", 10.5)
    assert acct.deposit(0.25) == pytest.approx(10.75)
    assert acct.withdraw(0.75) == pytest.approx(10.0)
    assert acct.balance == pytest.approx(10.0)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_deposit_and_withdraw_return_the_new_balance(approach):
    acct = approach("Asha", 100)
    assert acct.deposit(1) == acct.balance == 101
    assert acct.withdraw(1) == acct.balance == 100


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_withdraw_the_whole_balance(approach):
    acct = approach("Asha", 75)
    assert acct.withdraw(75) == 0
    assert acct.balance == 0
    # a second withdrawal now has nothing to take from
    with pytest.raises(error_class(approach)):
        acct.withdraw(1)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_zero_starting_balance_is_allowed(approach):
    assert approach("Asha", 0).balance == 0


# --- Encapsulation ----------------------------------------------------------

@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_balance_and_owner_are_read_only(approach):
    acct = approach("Asha", 100)
    with pytest.raises(AttributeError):
        acct.balance = 5
    with pytest.raises(AttributeError):
        acct.owner = "x"
    assert acct.balance == 100
    assert acct.owner == "Asha"


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_balance_and_owner_are_properties(approach):
    assert isinstance(approach.target.__dict__["balance"], property)
    assert isinstance(approach.target.__dict__["owner"], property)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_two_accounts_are_independent(approach):
    a = approach("Asha", 100)
    b = approach("Ben", 10)
    a.deposit(5)
    b.withdraw(3)
    assert (a.balance, b.balance) == (105, 7)
    assert (a.owner, b.owner) == ("Asha", "Ben")


# --- Refused withdrawals ----------------------------------------------------

@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("start, amount", [(100, 100.01), (100, 101), (0, 1), (5.5, 6)])
def test_withdraw_more_than_the_balance_is_refused(approach, start, amount):
    acct = approach("Asha", start)
    with pytest.raises(error_class(approach)):
        acct.withdraw(amount)
    assert acct.balance == start


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_insufficient_funds_error_is_an_exception_class(approach):
    approach.target                                # skips the test while BankAccount is not written yet
    err = error_class(approach)
    assert isinstance(err, type) and issubclass(err, Exception)


# --- Text -------------------------------------------------------------------

@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_repr(approach):
    assert repr(approach("Asha", 100)) == "BankAccount(owner='Asha', balance=100)"
    assert repr(approach("Ben")) == "BankAccount(owner='Ben', balance=0)"
    acct = approach("Asha", 100)
    acct.deposit(50)
    assert repr(acct) == "BankAccount(owner='Asha', balance=150)"


# --- Bad inputs -------------------------------------------------------------

@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("owner, exc", [
    (5, TypeError), (None, TypeError), (["Asha"], TypeError),
    ("", ValueError), ("  ", ValueError), ("\t", ValueError),
])
def test_bad_owner(approach, owner, exc):
    with pytest.raises(exc):
        approach(owner, 10)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("balance, exc", [
    ("100", TypeError), (True, TypeError), (None, TypeError), ([1], TypeError),
    (-1, ValueError), (-0.01, ValueError),
])
def test_bad_starting_balance(approach, balance, exc):
    with pytest.raises(exc):
        approach("Asha", balance)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
@pytest.mark.parametrize("method", ["deposit", "withdraw"])
@pytest.mark.parametrize("amount, exc", [
    ("10", TypeError), (None, TypeError), (True, TypeError), ([5], TypeError),
    (0, ValueError), (-5, ValueError), (-0.5, ValueError),
])
def test_bad_amount_changes_nothing(approach, method, amount, exc):
    acct = approach("Asha", 100)
    with pytest.raises(exc):
        getattr(acct, method)(amount)
    assert acct.balance == 100


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_bad_amount_beats_insufficient_funds(approach):
    # a bad amount is reported as a type/value problem, not as missing money
    acct = approach("Asha", 0)
    with pytest.raises(ValueError) as info:
        acct.withdraw(-5)
    assert not isinstance(info.value, error_class(approach))


# --- Approach 2: exception data and history ---------------------------------

@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_error_is_a_value_error_with_data(approach):
    needs_history(approach)
    err = error_class(approach)
    assert issubclass(err, ValueError)
    acct = approach("Asha", 100)
    with pytest.raises(ValueError) as info:      # `except ValueError` also catches it
        acct.withdraw(150)
    e = info.value
    assert isinstance(e, err)
    assert (e.balance, e.requested, e.shortfall) == (100, 150, 50)
    assert str(e) == "cannot withdraw 150: balance is 100 (short by 50)"


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_error_data_with_floats(approach):
    needs_history(approach)
    acct = approach("Asha", 10.5)
    with pytest.raises(error_class(approach)) as info:
        acct.withdraw(12.0)
    assert info.value.shortfall == pytest.approx(1.5)
    assert "12.0" in str(info.value) and "10.5" in str(info.value)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_error_can_be_built_directly(approach):
    needs_history(approach)
    e = error_class(approach)(100, 130)
    assert (e.balance, e.requested, e.shortfall) == (100, 130, 30)
    assert "130" in str(e) and "30" in str(e)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_history_lists_successful_transactions_in_order(approach):
    needs_history(approach)
    acct = approach("Asha", 100)
    assert acct.history == []                      # the starting balance is not a transaction
    acct.deposit(50)
    acct.withdraw(30)
    acct.deposit(5.5)
    assert acct.history == [("deposit", 50), ("withdraw", 30), ("deposit", 5.5)]
    assert all(type(item) is tuple for item in acct.history)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_history_skips_refused_and_bad_calls(approach):
    needs_history(approach)
    acct = approach("Asha", 100)
    with pytest.raises(error_class(approach)):
        acct.withdraw(500)
    with pytest.raises(TypeError):
        acct.deposit("5")
    with pytest.raises(ValueError):
        acct.withdraw(0)
    assert acct.history == []
    acct.withdraw(100)
    assert acct.history == [("withdraw", 100)]


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_history_is_a_copy_and_read_only(approach):
    needs_history(approach)
    acct = approach("Asha", 100)
    acct.deposit(10)
    snapshot = acct.history
    snapshot.append(("deposit", 999))
    snapshot.clear()
    assert acct.history == [("deposit", 10)]
    assert acct.history is not acct.history        # a new list every time
    with pytest.raises(AttributeError):
        acct.history = []
    assert isinstance(approach.target.__dict__["history"], property)


@pytest.mark.parametrize("approach", APPROACHES, ids=repr)
def test_histories_are_per_account(approach):
    needs_history(approach)
    a, b = approach("Asha", 10), approach("Ben", 10)
    a.deposit(1)
    assert a.history == [("deposit", 1)]
    assert b.history == []
