"""Tests for every Descriptive Stats solution and revisit. Run: pytest descriptive-stats-from-scratch -v

YOU write this file. Start simple (plain test_ functions with assert), then
move to pytest.raises, pytest.approx and @pytest.mark.parametrize.
two-sum/test_two_sum.py shows the full layout. Floats: compare with
pytest.approx(expected), never with ==.

Test plan (what to cover; you choose the exact numbers):
  mean
    1. [1, 2, 3, 4] -> 2.5; a single value; negative numbers; floats
       (0.1, 0.2, 0.3 -> 0.2 with approx).
    2. The list is not changed by the call.
  median
    3. Odd count, even count (mean of the middle two), unsorted input,
       a single value, two values, duplicates.
  mode
    4. One clear winner; a tie -> the smallest of the tied values;
       all values distinct -> the smallest value; negatives; floats.
  std
    5. [2, 4, 4, 4, 5, 5, 7, 9]: population std 2.0, sample std 2.138...
    6. A constant list -> 0.0; one value with sample=False -> 0.0.
    7. One value with sample=True -> ValueError.
  percentile
    8. q = 0 is the minimum, q = 100 the maximum, q = 50 equals the median.
    9. [1, 2, 3, 4, 5] at q = 25 -> 2.0; [1, 2, 3, 4] at q = 25 -> 1.75
       (interpolation); [10, 20, 30, 40, 50] at q = 90 -> 46.0.
   10. Unsorted input gives the same answer as sorted input.
  Bad inputs (every function)
   11. An empty list -> ValueError; None or a tuple -> TypeError; a list
       with a string in it -> TypeError.
   12. percentile only: q = -1 or 101 -> ValueError; q = 50.5 or "50" -> TypeError.
  Cross-check
   13. 1,000 random lists: your median, std and percentile (q = 0..100)
       match numpy.median / numpy.std(ddof=1) / numpy.percentile
       (numpy is only used inside the test, not in the solutions).

When you're done, Claude runs your tests against deliberately buggy versions
to see which bugs they catch.
"""
import pytest

from helpers import approaches

MEAN = approaches(__file__, "mean")
MEDIAN = approaches(__file__, "median")
MODE = approaches(__file__, "mode")
STD = approaches(__file__, "std")
PERCENTILE = approaches(__file__, "percentile")

# TODO: your tests here
