"""Tests for every First Unique Character in a String solution and revisit. Run: pytest 04-dictionaries-hash-maps/first-unique-character-in-a-string -v

YOU write this file. Start simple (plain test_ functions with assert), then
move to pytest.raises and @pytest.mark.parametrize when you're ready.
ransom-note/test_ransom_note.py and two-sum/test_two_sum.py show the layout.

Test plan (what to cover; you choose the exact strings):
  Basic cases
    1. The LeetCode examples: "leetcode" -> 0, "loveleetcode" -> 2, "aabb" -> -1.
    2. The unique character is first, in the middle, and last.
  Counting (the heart of the problem)
    3. A character that appears exactly twice is NOT unique; three times neither.
    4. The first unique one wins when there are several ("abcab" -> 2).
    5. Every character repeats -> -1 ("abab", "aabbcc").
  Edge cases
    6. "" -> -1; a single character -> 0; two different characters -> 0.
    7. Case matters ("aA" -> 0); digits, spaces and punctuation count as characters.
    8. Unicode ("héllo", an emoji) works like any other character.
  Bad inputs
    9. None, a number or a list instead of a str -> TypeError.
  Size and random
   10. A 100,000-character string finishes quickly (brute force is O(n^2): leave it
       out with SLOW = {"brute_force"} like two-sum/test_two_sum.py).
   11. 1,000 random strings compared with a simple reference check.

When you're done, Claude runs your tests against deliberately buggy versions
of firstUniqChar to see which bugs they catch.
"""
import pytest

from helpers import approaches

APPROACHES = approaches(__file__, "firstUniqChar")

# TODO: your tests here
