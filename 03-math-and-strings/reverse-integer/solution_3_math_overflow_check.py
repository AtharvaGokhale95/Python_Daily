"""
Reverse Integer | Approach 3: Digit by digit with math, overflow check before each step
Topic: Math | Difficulty: Medium
https://leetcode.com/problems/reverse-integer/

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If
reversing `x` makes the value leave the signed 32-bit range
[-2**31, 2**31 - 1], return 0.
Example: 123 -> 321; -123 -> -321; 120 -> 21.

Python integers never overflow, so you have to check the range yourself.

Idea: The same digit loop as approach 2, but before each rev = rev * 10 + digit it
tests whether that step would pass INT_MAX = 2**31 - 1 (rev > INT_MAX // 10, or
rev == INT_MAX // 10 with a digit above 7) and returns 0 early, the way it must
be done where integers overflow.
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
        
        # signed integers use 1 bit for the sign "-". so we are left with 2**31 bits for the integers in a 32-bit range
        # as this problem can contain signed integers, the condition will be - 2**31 <= x <= 2**31 - 1
        # 0 takes one of the positive slot so the upper limit is 2**31 - 1
        
        # Example: 3 bit integer: 2**3 = 8
        # -4, -3, -2, -1, 0, 1, 2, 3 (so we need to stop at 2**3 - 1: 8 - 1 = 7)
        
        # 2**32 = 2147483648
        INT_MAX = 2**31 - 1                 # (2**31 - 1) = 2147483647
        
        n = abs(x)
        rev = 0
        
        while n > 0:
            
            digit = n % 10                  # we secure the last digit of n before updating n
            n = n // 10
            
            # would rev * 10 + digit go past INT_MAX? stop before it happens
            if rev > INT_MAX // 10 or (rev == INT_MAX// 10 and digit > 7):
                return 0
            
            rev = rev * 10 + digit
            
        return -rev if x < 0 else rev
            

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
