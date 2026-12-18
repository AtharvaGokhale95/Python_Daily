"""Tests for every Ransom Note solution and revisit. Run: pytest 04-dictionaries-hash-maps/ransom-note -v

YOU write this file. Start simple (plain test_ functions with assert), then
move to pytest.raises and @pytest.mark.parametrize when you're ready.
two-sum/test_two_sum.py shows the full layout.

Test plan (what to cover; you choose the exact strings):
  Basic cases
    1. The LeetCode examples: ("a", "b") -> False, ("aa", "ab") -> False,
       ("aa", "aab") -> True.
    2. Same letters in a different order -> True ("abc" from "cba").
    3. The magazine has more letters than needed (extra letters are fine).
  Counting (the heart of the problem)
    4. A letter needed twice but present once -> False; present exactly twice -> True.
    5. The magazine has enough letters in total but not enough of ONE letter.
    6. Identical strings -> True; the note is longer than the magazine -> False.
  Edge cases
    7. ransomNote = "" -> True (even with magazine = ""); ransomNote = "a", magazine = "" -> False.
    8. One-letter strings; all 26 letters; a very repeated letter ("z" * 1000).
  Bad inputs
    9. None, a number or a list instead of a str, for either argument -> TypeError.
   10. Upper-case letters, digits, spaces or punctuation in either string -> ValueError.
  Size and random
   11. 100,000-letter strings finish quickly (leave str_count out if it is too slow;
       SLOW = {"str_count"} like two-sum/test_two_sum.py).
   12. 1,000 random pairs compared with a Counter check:
       not (Counter(note) - Counter(mag)).

When you're done, Claude runs your tests against deliberately buggy versions
of canConstruct to see which bugs they catch.
"""
import pytest

from helpers import approaches

APPROACHES = approaches(__file__, "canConstruct")

# TODO: your tests here
