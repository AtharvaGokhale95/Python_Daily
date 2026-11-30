"""
Add Binary | Revisit 1 of 3 (due 2026-11-30)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/add-binary/

Given two binary strings `a` and `b`, return their sum as a binary string.
Example: a = "11", b = "1" -> "100"; a = "1010", b = "1011" -> "10101"

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- built_in_conversion: let Python convert the strings to ints and back.
- carry: pad the shorter string with zeros, then add column by column from the right.
- carry_without_padding: the same column addition with two indices and no padding.
Validation: raise TypeError when a or b is not a string; raise ValueError when
either is empty or has a character other than 0 and 1.
Run the tests: pytest add-binary -k revisit -v

Approach 1: Built-in conversion      | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: Carry with padding       | Time: O(?) | Space: O(?) | Result: TODO
Approach 3: Carry without padding    | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def addBinary_built_in_conversion(self, a: str, b: str) -> str:
        """Approach 1: Built-in conversion."""
        # TODO: write your solution here
        raise NotImplementedError

    def addBinary_carry(self, a: str, b: str) -> str:
        """Approach 2: Carry with padding."""
        # TODO: write your solution here
        raise NotImplementedError

    def addBinary_carry_without_padding(self, a: str, b: str) -> str:
        """Approach 3: Carry without padding."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(a: str, b: str) -> None:
        # TODO: write the validation here, then call self._validate(a, b) first in each method
        raise NotImplementedError
