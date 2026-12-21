"""
Reverse Integer | Revisit 1 (Saturday 2026-11-28)
Topic: Math | Difficulty: Medium
https://leetcode.com/problems/reverse-integer/

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If
reversing `x` makes the value leave the signed 32-bit range
[-2**31, 2**31 - 1], return 0.
Example: 123 -> 321; -123 -> -321; 120 -> 21.

Python integers never overflow, so you have to check the range yourself.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- string_reversal: Approach 1, String reversal
- math_check_at_end: Approach 2, Digit by digit with math, range check at the end
- math_overflow_check: Approach 3, Digit by digit with math, overflow check before each step
Run the tests: pytest 03-math-and-strings/reverse-integer -k revisit -v

Approach 1: String reversal | Time: O(d) | Space: O(d) | Result: needed help
Approach 2: Digit by digit with math, range check at the end | Time: O(d) | Space: O(1) | Result: needed help
Approach 3: Digit by digit with math, overflow check before each step | Time: O(d) | Space: O(1) | Result: needed help
d = number of digits (at most 10 here).
Overall: needed help (done Mon 2026-12-21, logged for the due Saturday 2026-11-28).
"""


class Solution:
    def reverse_string_reversal(self, x: int) -> int:
        """Approach 1: String reversal."""
        
        self._validate(x)
        
        # int is not iterable, so convert into str
        # to handle negative integers, determine the absolute value of x
        # abs(x): 123 -> 123; -123 -> 123
        # str(abs(x)): "123"
        # str(abs(x))[::-1]: 123 -> 321; -123 -> 321
        x_str_rev = str(abs(x))[::-1]
        
        # we need to return an int -> convert str to int
        # converting to int also handles: 021 -> 21
        x_int_rev = int(x_str_rev)
        
        result = -x_int_rev if x < 0 else x_int_rev
        
        # 32-bit range check
        if -2**31 <= result <= 2**31 - 1:
            return result
        return 0

    def reverse_math_check_at_end(self, x: int) -> int:
        """Approach 2: Digit by digit with math, range check at the end."""
        
        self._validate(x)
        
        # using // and %
        # //: floor division: integer division -> removes last digit
        # %: modulus: remainder -> returns last digit
        
        x_abs = abs(x)
        
        rev = 0
        
        while x_abs > 0:
            rev = rev * 10 + x_abs % 10                 # returns the last digit, with every new entry the digit is moved 1 place right
            x_abs = x_abs // 10                         # drops the last digit that is added to rev
        
        result = -rev if x < 0 else rev
        
        # 32-bit range check:
        if -2**31 <= result <= 2**31 -1:
            return result
        return 0
        

    def reverse_math_overflow_check(self, x: int) -> int:
        """Approach 3: Digit by digit with math, overflow check before each step."""
        
        self._validate(x)
        
        # calculate absolute value:
        x_abs = abs(x)
        
        # MAX_LIMIT: The reversed value should be within signed 32 bit range: 
        # 1 bit for sign makes range: -2**31 to 2**31
        # 0 takes 1 more bit from positive range: -2**31 to 2**31 - 1
        # lower limit: -2**31
        # upper limit: 2**31 - 1 -> 2147483648 - 1 = 2147483647
        INT_MAX = 2**31 - 1                 # 2147483647
        
        # initialize rev to 0
        rev = 0
        
        # while loop: x_abs > 0:
        
        while x_abs > 0:
            
            # we need to check value of rev before adding every new digit:
            # separately secure the last digit from x_abs
            digit = x_abs % 10
            
            # update: x_abs
            x_abs = x_abs // 10             # drop the last digit
            
            # check: after adding digit to rev; rev > 2**31 - 1 (INT_MAX):
            # 1. The end case is possible only when the digit is the last possible digit in rev: 
            #   1. rev > INT_MAX // 10 (214748364) -> rev = 214748365; any new digit will be greater than 2147483647
            #   2. rev == INT_MAX // 10 (214748364) -> rev = 214748364; the last digit has to be less than 7 so that rev > 2147483647
            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                return 0                                                        # value of rev is out of the 32 bit signed integer range
            
            # if the control doesn't go inside the above if loop; rev is in range then we can add the digit to rev
            rev = rev * 10 + digit
            
        # handle the - sign"
        result = -rev if x < 0 else rev
        return result
                        
            

    @staticmethod
    def _validate(x: int) -> None:
        if not isinstance(x, int):
            raise TypeError(f"x must be an int, got {type(x).__name__}")
        if not -2**31 <= x <= 2**31 - 1:
            raise ValueError(f"x must fit in a signed 32-bit integer, got {x}")

if __name__ == "__main__":
    s = Solution()
    # reverse_string_reversal
    print(s.reverse_string_reversal(123))   # 321
    print(s.reverse_string_reversal(-123))   # -321
    print(s.reverse_string_reversal(120))   # 21
    print(s.reverse_string_reversal(1534236469))   # 0
    # reverse_math_check_at_end
    print(s.reverse_math_check_at_end(123))   # 321
    print(s.reverse_math_check_at_end(-123))   # -321
    print(s.reverse_math_check_at_end(120))   # 21
    print(s.reverse_math_check_at_end(1534236469))   # 0
    # reverse_math_overflow_check
    print(s.reverse_math_overflow_check(123))   # 321
    print(s.reverse_math_overflow_check(-123))   # -321
    print(s.reverse_math_overflow_check(120))   # 21
    print(s.reverse_math_overflow_check(1534236469))   # 0
