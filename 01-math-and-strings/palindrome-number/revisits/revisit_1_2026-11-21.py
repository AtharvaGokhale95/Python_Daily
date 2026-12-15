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
Run the tests: pytest 01-math-and-strings/palindrome-number -k revisit -v

Approach 1: String reversal | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: Two pointers | Time: O(?) | Space: O(?) | Result: TODO
Approach 3: Reverse half the number | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def isPalindrome_string_reversal(self, x: int) -> bool:
        """Approach 1: String reversal."""
        # TODO: write your solution here
        raise NotImplementedError

    def isPalindrome_two_pointers(self, x: int) -> bool:
        """Approach 2: Two pointers."""
        # TODO: write your solution here
        raise NotImplementedError

    def isPalindrome_reverse_half(self, x: int) -> bool:
        """Approach 3: Reverse half the number."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(x: int) -> None:
        # TODO: write the validation here, then call it first in each method
        raise NotImplementedError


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
