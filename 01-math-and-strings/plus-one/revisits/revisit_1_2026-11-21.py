"""
Plus One | Revisit 1 (Saturday 2026-11-21)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/plus-one/

You are given a large integer as a list `digits`, most significant digit
first, with no leading 0s. Add one to the integer and return the resulting
list of digits.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- string_conversion: Approach 1, String conversion
- map: Approach 2, Using map()
- carry: Approach 3, Carry from the right (in place)
Run the tests: pytest 01-math-and-strings/plus-one -k revisit -v

Approach 1: String conversion | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: Using map() | Time: O(?) | Space: O(?) | Result: TODO
Approach 3: Carry from the right (in place) | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def plusOne_string_conversion(self, digits: list[int]) -> list[int]:
        """Approach 1: String conversion."""
        # TODO: write your solution here
        raise NotImplementedError

    def plusOne_map(self, digits: list[int]) -> list[int]:
        """Approach 2: Using map()."""
        # TODO: write your solution here
        raise NotImplementedError

    def plusOne_carry(self, digits: list[int]) -> list[int]:
        """Approach 3: Carry from the right (in place)."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(digits: list[int]) -> None:
        # TODO: write the validation here, then call it first in each method
        raise NotImplementedError


if __name__ == "__main__":
    s = Solution()
    # plusOne_string_conversion
    print(s.plusOne_string_conversion([1, 2, 3]))   # [1, 2, 4]
    print(s.plusOne_string_conversion([9, 9]))   # [1, 0, 0]
    # plusOne_map
    print(s.plusOne_map([1, 2, 3]))   # [1, 2, 4]
    print(s.plusOne_map([9, 9]))   # [1, 0, 0]
    # plusOne_carry
    print(s.plusOne_carry([1, 2, 3]))   # [1, 2, 4]
    print(s.plusOne_carry([9, 9]))   # [1, 0, 0]
