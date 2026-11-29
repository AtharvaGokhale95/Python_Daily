"""Tests for every Reverse Integer solution and revisit. Run: pytest reverse-integer -v

YOU write this file. Start simple (plain test_ functions with assert), then
move to pytest.raises and @pytest.mark.parametrize when you're ready.
two-sum/test_two_sum.py shows the full layout.

Test plan (what to cover; you choose the exact numbers):
  Normal numbers
    1. A positive number (123) and a negative one (-123): the sign is kept.
    2. Trailing zeros disappear (120 -> 21, 1200 -> 21), and 0 stays 0.
    3. A single digit (7, -7) and a palindrome (1221) stay the same.
  Overflow -> 0
    4. A reversal that is too big: 1534236469 (reversed 9646324351).
    5. The 32-bit limits themselves: 2147483647 and -2147483648.
    6. The edge: 1463847412 reverses to 2147483641 (still fits, so it is
       returned) while 1563847412 reverses to 2147483651 (too big, so 0).
       Do the same on the negative side.
  Bad inputs
    7. A string, a float or None -> TypeError.
    8. 2**31 and -2**31 - 1 (not 32-bit numbers to begin with) -> ValueError.
  All approaches together
    9. 10,000 random 32-bit numbers: every approach must give the same answer
       as the simple string version.

When you're done, Claude runs your tests against deliberately buggy versions
of reverse to see which bugs they catch.
"""
import pytest

from helpers import approaches

APPROACHES = approaches(__file__, "reverse")

# TODO: your tests here
