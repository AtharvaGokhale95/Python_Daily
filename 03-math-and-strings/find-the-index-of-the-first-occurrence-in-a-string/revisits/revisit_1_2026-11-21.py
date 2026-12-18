"""
Find the Index of the First Occurrence in a String | Revisit 1 (Saturday 2026-11-21)
Topic: Strings | Difficulty: Easy
https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

Given two strings `haystack` and `needle`, return the index of the first
occurrence of `needle` in `haystack`, or -1 if `needle` is not part of
`haystack`.
Example: haystack = "sadbutsad", needle = "sad" -> 0

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- built_in_method: Approach 1, Built-in method
- for_loop: Approach 2, For loop
Run the tests: pytest 03-math-and-strings/find-the-index-of-the-first-occurrence-in-a-string -k revisit -v

Approach 1: Built-in method | Time: O(h * n) worst case, usually much faster | Space: O(1) | Result: needed help
Approach 2: For loop | Time: O(h * n) | Space: O(n) for each slice | Result: needed help
h = len(haystack), n = len(needle).
Overall: needed help (done Tue 2026-12-15, logged for the due Saturday 2026-11-21).
"""


class Solution:
    def strStr_built_in_method(self, haystack: str, needle: str) -> int:
        self._validate(haystack, needle)
        """Approach 1: Built-in method."""
        # there are 2 built-In methods to locate a substring in a string
        # 1. find(): returns -1 if not found
        # 2. index(): returns ValueError if not found
        return haystack.find(needle)
        

    def strStr_for_loop(self, haystack: str, needle: str) -> int:
        self._validate(haystack, needle)
        """Approach 2: For loop."""
        
        h = len(haystack)
        n = len(needle)
        
        # h - n + 1: the last possible idx where the needle string can start
        for i in range(0, h - n + 1):
            # Need to check at each idx in haystack, if the next n chars == needle
            if haystack[i: i + n] == needle:
                return i
        return -1

    @staticmethod
    def _validate(haystack: str, needle: str) -> None:
        if not isinstance(haystack, str):
            raise TypeError(f"haystack must be a str, got {type(haystack).__name__}")
        if not isinstance(needle, str):
            raise TypeError(f"needle must be a str, got {type(needle).__name__}")
        if not haystack or not needle:
            raise ValueError("haystack and needle must not be empty")


if __name__ == "__main__":
    s = Solution()
    # strStr_built_in_method
    print(s.strStr_built_in_method("sadbutsad", "sad"))   # 0
    print(s.strStr_built_in_method("leetcode", "leeto"))   # -1
    # strStr_for_loop
    print(s.strStr_for_loop("sadbutsad", "sad"))   # 0
    print(s.strStr_for_loop("leetcode", "leeto"))   # -1
