"""
Reverse Integer | Approach 1: String reversal
Topic: Math | Difficulty: Medium
https://leetcode.com/problems/reverse-integer/

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If
reversing `x` makes the value leave the signed 32-bit range
[-2**31, 2**31 - 1], return 0.
Example: 123 -> 321; -123 -> -321; 120 -> 21.

Python integers never overflow, so you have to check the range yourself.

Idea: TODO (str(abs(x))[::-1] reverses the digits as text (a slice with step -1); int() turns it back and drops leading zeros; put the sign back, then check the 32-bit range)
Time: O(?) | Space: O(?)
"""


class Solution:
    def reverse(self, x: int) -> int:
        """Return x with its digits reversed, or 0 if the result leaves the 32-bit range.

        Args:
            x (int): A signed 32-bit integer, -2**31 <= x <= 2**31 - 1.

        Raises:
            TypeError: x is not an int.
            ValueError: x is outside the signed 32-bit range.

        Returns:
            The reversed integer (sign kept, no leading zeros), or 0 when it
            would be below -2**31 or above 2**31 - 1.
        """
        self._validate(x)
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(x: int) -> None:
        if not isinstance(x, int):
            raise TypeError(f"x must be an int, got {type(x).__name__}")
        if not -2**31 <= x <= 2**31 - 1:
            raise ValueError(f"x must fit in a signed 32-bit integer, got {x}")
