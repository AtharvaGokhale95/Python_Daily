"""
Find the Index of the First Occurrence in a String | Revisit 1 of 3 (due 2026-11-28)
Topic: Strings | Difficulty: Easy
https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

Given two strings `haystack` and `needle`, return the index of the first
occurrence of `needle` in `haystack`, or -1 if `needle` is not part of
`haystack`.
Example: haystack = "sadbutsad", needle = "sad" -> 0

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- built_in_method: let a string method do the search.
- for_loop: try every start position and compare the slice with needle.
Validation: raise TypeError when haystack or needle is not a string; raise
ValueError when either is empty.
Run the tests: pytest find-the-index-of-the-first-occurrence-in-a-string -k revisit -v

Approach 1: Built-in method | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: For loop        | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def strStr_built_in_method(self, haystack: str, needle: str) -> int:
        """Approach 1: Built-in method."""
        # TODO: write your solution here
        raise NotImplementedError

    def strStr_for_loop(self, haystack: str, needle: str) -> int:
        """Approach 2: For loop."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(haystack: str, needle: str) -> None:
        # TODO: write the validation here, then call self._validate(...) first in each method
        raise NotImplementedError
