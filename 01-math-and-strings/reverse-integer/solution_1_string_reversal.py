"""
Reverse Integer | Approach 1: String reversal
Topic: Math | Difficulty: Medium
https://leetcode.com/problems/reverse-integer/

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If
reversing `x` makes the value leave the signed 32-bit range
[-2**31, 2**31 - 1], return 0.
Example: 123 -> 321; -123 -> -321; 120 -> 21.

Python integers never overflow, so you have to check the range yourself.

Idea: Reverse the digits as text: str(abs(x))[::-1] drops the sign and reverses
the characters, and int() turns them back into a number (leading zeros vanish).
Put the sign back, then check the 32-bit range on the reversed number and
return 0 when it doesn't fit.
Time: O(d) | Space: O(d), d = number of digits (at most 10 here, so effectively O(1))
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
        
        # int is not iterable, so convert x to string in order to reverse it and determine the absolute value of x
        x_rev = int(str(abs(x))[::-1])
        
        # check for negative integers
        result = -x_rev if x < 0 else x_rev
        
        # 32-bit range check
        if -2**31 <= result <= 2**31 - 1:
            return result
        return 0
        
    @staticmethod
    def _validate(x: int) -> None:
        if not isinstance(x, int):
            raise TypeError(f"x must be an int, got {type(x).__name__}")
        if not -2**31 <= x <= 2**31 - 1:
            raise ValueError(f"x must fit in a signed 32-bit integer, got {x}")


if __name__ == "__main__":
    s = Solution()
    print(s.reverse(123))   # 321
    print(s.reverse(-123))   # -321
    print(s.reverse(120))   # 21
    print(s.reverse(1534236469))   # 0
