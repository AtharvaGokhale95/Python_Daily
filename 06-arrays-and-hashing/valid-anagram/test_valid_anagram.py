"""Tests for every Valid Anagram solution and revisit. Run: pytest 06-arrays-and-hashing/valid-anagram -v

YOU write this file. Start simple (plain test_ functions with assert), then
move to pytest.raises and @pytest.mark.parametrize when you're ready.
two-sum/test_two_sum.py shows the full layout.

Test plan (what to cover; you choose the exact strings):
  True cases
    1. The LeetCode example: "anagram" and "nagaram".
    2. Two empty strings; a one-letter pair that matches ("a", "a").
    3. The same string twice; a string and its reverse.
  False cases
    4. "rat" and "car" (different letters).
    5. Different lengths ("a" and "ab", "" and "a").
    6. Same length, same letters, different counts ("aab" and "abb",
       "aacc" and "ccac").
  Characters
    7. Case matters: "Listen" and "silent" -> False.
    8. Unicode and digits: "ñandú" and "úndañ" -> True.
       (The array_26 approach only accepts a-z: leave it out of the tests in
       2 and 7-8, using the SLOW = {"brute_force"} idea from
       two-sum/test_two_sum.py.)
  Bad inputs
    9. None, a number, or a list where a string belongs -> TypeError.
   10. array_26 only: a character outside a-z -> ValueError.
  Size
   11. Two 100,000-character strings that are anagrams, and two that differ
       only in the last character.

When you're done, Claude runs your tests against deliberately buggy versions
of isAnagram to see which bugs they catch.
"""
import pytest

from helpers import approaches

APPROACHES = approaches(__file__, "isAnagram")

# TODO: your tests here
