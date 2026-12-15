"""
Add Binary | Revisit 1 (Saturday 2026-11-21)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/add-binary/

Given two binary strings `a` and `b`, return their sum as a binary string.
Example: a = "11", b = "1" -> "100"; a = "1010", b = "1011" -> "10101"

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- built_in_conversion: Approach 1, Built-in conversion
- carry: Approach 2, Carry from the right
- carry_without_padding: Approach 3, Carry without padding
Run the tests: pytest 01-math-and-strings/add-binary -k revisit -v

Approach 1: Built-in conversion | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: Carry from the right | Time: O(?) | Space: O(?) | Result: TODO
Approach 3: Carry without padding | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def addBinary_built_in_conversion(self, a: str, b: str) -> str:
        """Approach 1: Built-in conversion."""
        # TODO: write your solution here
        raise NotImplementedError

    def addBinary_carry(self, a: str, b: str) -> str:
        """Approach 2: Carry from the right."""
        # TODO: write your solution here
        raise NotImplementedError

    def addBinary_carry_without_padding(self, a: str, b: str) -> str:
        """Approach 3: Carry without padding."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(a: str, b: str) -> None:
        # TODO: write the validation here, then call it first in each method
        raise NotImplementedError


if __name__ == "__main__":
    s = Solution()
    # addBinary_built_in_conversion
    print(s.addBinary_built_in_conversion("11", "1"))   # 100
    print(s.addBinary_built_in_conversion("1010", "1011"))   # 10101
    # addBinary_carry
    print(s.addBinary_carry("11", "1"))   # 100
    print(s.addBinary_carry("1010", "1011"))   # 10101
    # addBinary_carry_without_padding
    print(s.addBinary_carry_without_padding("11", "1"))   # 100
    print(s.addBinary_carry_without_padding("1010", "1011"))   # 10101
