"""
Palindrome Number | Revisit 1 (Saturday 2026-11-21)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/palindrome-number/

Given an integer `x`, return True if `x` is a palindrome, and False
otherwise. A palindrome reads the same forwards and backwards
(121 is a palindrome; -121 and 10 are not).

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- string_reversal: Approach 1, String reversal
- two_pointers: Approach 2, Two pointers
- reverse_half: Approach 3, Reverse half the number
Run the tests: pytest 03-math-and-strings/palindrome-number -k revisit -v

Approach 1: String reversal | Time: O(d) | Space: O(d) | Result: needed help
Approach 2: Two pointers | Time: O(d) | Space: O(d) | Result: needed help
Approach 3: Reverse half the number | Time: O(d) | Space: O(1) | Result: needed help
d = number of digits. Overall: needed help (done Mon 2026-12-14, logged for the due Saturday 2026-11-21).
"""


class Solution:
    def isPalindrome_string_reversal(self, x: int) -> bool:
        
        self._validate(x)
        
        """Approach 1: String reversal."""
        # x is an int
        # To use [::-1] - string reversal using slicing, we need to have an iterable, so converted x into string
        x_str = str(x)
        x_str_rev = x_str[::-1]
        return x_str_rev == x_str

    def isPalindrome_two_pointers(self, x: int) -> bool:
        
        self._validate(x)
        
        """Approach 2: Two pointers."""
        
        # To iterate, we need to convert int into str
        x_str = str(x)
        
        # As we have two pointers; we need head and tail
        head = 0
        tail = len(x_str) - 1
        
        while head < tail:
            if x_str[head] != x_str[tail]:
                return False
            head += 1
            tail -= 1
        return True

    def isPalindrome_reverse_half(self, x: int) -> bool:
        
        self._validate(x)
        
        """Approach 3: Reverse half the number."""
        # For this approach, we will not be converting x to string
        
        # We use % and // for this approach
        # // (floor division): 123 // 10 = 12 (Drops the last digit)
        # % (modulo): 123 % 10 = 3 (the remainder)
        
        # negative number and number ending in 0 is never a Palindrome
        if (x < 0) or (x % 10 == 0 and x != 0):
            return False
        
        reverse = 0
        
        # We while loop: Condition 
        while x > reverse:
            reverse = reverse * 10 + x % 10
            x = x // 10
        
        # Even number of digits: the halves match exactly (1221 -> 12 and 12): x == reverse
        # Odd number of digits: rev ends with the middle digit (12321 -> 12 and 123), 
        # so rev // 10 drops it before comparing.
        return x == reverse or x == reverse // 10

    @staticmethod
    def _validate(x: int) -> None:
        if not isinstance(x, int):
            raise TypeError(f"x must be an int, got {type(x).__name__}")


if __name__ == "__main__":
    s = Solution()
    # isPalindrome_string_reversal
    print(s.isPalindrome_string_reversal(121))   # True
    print(s.isPalindrome_string_reversal(-121))   # False
    print(s.isPalindrome_string_reversal(10))   # False
    # isPalindrome_two_pointers
    print(s.isPalindrome_two_pointers(121))   # True
    print(s.isPalindrome_two_pointers(-121))   # False
    print(s.isPalindrome_two_pointers(10))   # False
    # isPalindrome_reverse_half
    print(s.isPalindrome_reverse_half(121))   # True
    print(s.isPalindrome_reverse_half(-121))   # False
    print(s.isPalindrome_reverse_half(10))   # False
