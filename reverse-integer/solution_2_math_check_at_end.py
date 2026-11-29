"""
Reverse Integer | Approach 2: Digit by digit with math, range check at the end
Topic: Math | Difficulty: Medium
https://leetcode.com/problems/reverse-integer/

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If
reversing `x` makes the value leave the signed 32-bit range
[-2**31, 2**31 - 1], return 0.
Example: 123 -> 321; -123 -> -321; 120 -> 21.

Python integers never overflow, so you have to check the range yourself.

Idea: TODO (peel digits off with % 10 and // 10 and build rev = rev * 10 + digit; work on abs(x) and put the sign back at the end, because % and // behave differently for negatives; check the 32-bit range once at the end)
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
