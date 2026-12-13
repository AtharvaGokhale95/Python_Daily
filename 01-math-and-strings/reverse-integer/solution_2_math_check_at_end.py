"""
Reverse Integer | Approach 2: Digit by digit with math, range check at the end
Topic: Math | Difficulty: Medium
https://leetcode.com/problems/reverse-integer/

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If
reversing `x` makes the value leave the signed 32-bit range
[-2**31, 2**31 - 1], return 0.
Example: 123 -> 321; -123 -> -321; 120 -> 21.

Python integers never overflow, so you have to check the range yourself.

Idea: Take the digits off the end of abs(x) with n % 10, drop them with n // 10,
and build the reversed number with rev = rev * 10 + digit. Put the sign back
afterwards, then check the 32-bit range once on the finished number.
Time: O(d) | Space: O(1), d = number of digits (at most 10 here)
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
        
        
        # create a new x_rev without converting x into string and using slicing
        # Use:
        # x % 10: returns the value from units place - remainder
        # x // 10: drops the value in units place - integer division
        
        # we will construct a new rev using % and // along with rev = rev * 10 + x
        rev = 0
        
        n = abs(x)          # we will retain x for the sign and create a new variable to run the while loop
        
        # cannot use for loop as x is int - need to use while loop
        while n > 0:            # this condition end only when there is nothing to work
            rev = rev * 10 + n % 10
            n = n // 10
        
        result = -rev if x < 0 else rev
        
        return result if -2**31 <= result <= 2**31 - 1 else 0
            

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
