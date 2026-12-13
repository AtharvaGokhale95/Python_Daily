"""Tests for every Reverse Integer solution and revisit. Run: pytest 01-math-and-strings/reverse-integer -v

What is covered:
  Normal numbers   sign kept, trailing zeros dropped, 0, single digits, a palindrome
  Overflow -> 0    a reversal that is too big, the 32-bit limits, the exact edge on both sides
  Bad inputs       str / float / None -> TypeError; numbers outside 32 bits -> ValueError
  Random check     10,000 random numbers of every length, checked against a one-line string reversal
"""
import random

import pytest

from helpers import approaches

APPROACHES = approaches(__file__, "reverse")

INT_MIN, INT_MAX = -2**31, 2**31 - 1  # -2147483648, 2147483647

CASES = [  # (x, expected)
    pytest.param(123, 321, id="positive"),
    pytest.param(-123, -321, id="negative-keeps-sign"),
    pytest.param(120, 21, id="trailing-zero"),
    pytest.param(1200, 21, id="two-trailing-zeros"),
    pytest.param(0, 0, id="zero"),
    pytest.param(7, 7, id="single-digit"),
    pytest.param(-7, -7, id="negative-single-digit"),
    pytest.param(1221, 1221, id="palindrome"),
    pytest.param(1534236469, 0, id="too-big-after-reversing"),
    pytest.param(2147483647, 0, id="int-max"),
    pytest.param(-2147483648, 0, id="int-min"),
    pytest.param(1463847412, 2147483641, id="edge-still-fits"),
    pytest.param(1563847412, 0, id="edge-just-too-big"),
    pytest.param(-1463847412, -2147483641, id="negative-edge-still-fits"),
    pytest.param(-1563847412, 0, id="negative-edge-just-too-big"),
]

BAD_INPUTS = [  # (x, expected exception)
    pytest.param("123", TypeError, id="string"),
    pytest.param(12.0, TypeError, id="float"),
    pytest.param(None, TypeError, id="none"),
    pytest.param(2**31, ValueError, id="above-32-bit"),
    pytest.param(-2**31 - 1, ValueError, id="below-32-bit"),
]


@pytest.mark.parametrize("solve", APPROACHES, ids=repr)
@pytest.mark.parametrize("x, expected", CASES)
def test_cases(solve, x, expected):
    assert solve(x) == expected


@pytest.mark.parametrize("solve", APPROACHES, ids=repr)
@pytest.mark.parametrize("x, exc", BAD_INPUTS)
def test_bad_inputs(solve, x, exc):
    with pytest.raises(exc):
        solve(x)


def _string_reversal(x):
    """Simple, obviously correct answer used to check every approach (not a test)."""
    rev = int(str(abs(x))[::-1])
    rev = -rev if x < 0 else rev
    return rev if INT_MIN <= rev <= INT_MAX else 0


@pytest.mark.parametrize("solve", APPROACHES, ids=repr)
def test_random_against_string_reversal(solve):
    rng = random.Random(30)
    for _ in range(10_000):
        # a random 32-bit number, cut down to a random length (1 to 10 digits)
        x = rng.randint(INT_MIN, INT_MAX) // 10 ** rng.randint(0, 9)
        assert solve(x) == _string_reversal(x), x
