"""Tests for every Word Frequency Counter solution and revisit. Run: pytest 02-dictionaries-hash-maps/word-frequency-counter -v

YOU write this file. Start simple (plain test_ functions with assert), then
move to pytest.raises and @pytest.mark.parametrize when you're ready.
two-sum/test_two_sum.py shows the full layout.

Test plan (what to cover; you choose the exact texts):
  Basic counting
    1. The example from the problem statement.
    2. One word; the same word three times; "" -> []; only punctuation/spaces -> [].
  Ordering
    3. Higher counts come first.
    4. Ties are alphabetical ("b a c" -> a, b, c each 1), including a tie that
       Counter.most_common() would order differently (first appearance).
  Splitting rules
    5. Case-insensitive: "Hat hat HAT" -> [("hat", 3)].
    6. Punctuation and newlines separate words: "end.Start", "a,b;c", "x\ny".
    7. Apostrophes: "don't" stays one word; "'quoted'" -> "quoted"; a lone "'" is dropped.
    8. Digits count as word characters: "route 66 route" -> [("route", 2), ("66", 1)].
  Return value
    9. The result is a list of tuples (check the type of the first item too).
   10. The input string is unchanged (strings can't change, but check you don't rely on it).
  Bad inputs
   11. None, a number, a list of words -> TypeError.
  Size
   12. A 100,000-word text (e.g. 1,000 distinct words repeated) finishes quickly
       and gives the right top entries.

When you're done, Claude runs your tests against deliberately buggy versions
of wordFrequency to see which bugs they catch.
"""
import pytest

from helpers import approaches

APPROACHES = approaches(__file__, "wordFrequency")

# TODO: your tests here
