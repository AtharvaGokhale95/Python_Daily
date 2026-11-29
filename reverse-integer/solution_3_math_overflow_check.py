"""
Reverse Integer | Approach 3: Digit by digit with math, overflow check before each step
Topic: Math | Difficulty: Medium
https://leetcode.com/problems/reverse-integer/

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If
reversing `x` makes the value leave the signed 32-bit range
[-2**31, 2**31 - 1], return 0.
Example: 123 -> 321; -123 -> -321; 120 -> 21.

Python integers never overflow, so you have to check the range yourself.

Idea: TODO (the same loop, but before rev = rev * 10 + digit test whether that step would pass INT_MAX = 2**31 - 1 (rev > INT_MAX // 10, or equal to it with a digit above 7) and return 0 early, the way it must be done where integers overflow)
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
