"""
Roman to Integer | Revisit 1 of 3 (due 2026-11-27)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/roman-to-integer/

Roman numerals use seven symbols: I = 1, V = 5, X = 10, L = 50, C = 100,
D = 500, M = 1000. Symbols are usually written largest to smallest, left to
right; a smaller symbol placed before a larger one is subtracted instead
(IV = 4, IX = 9, XL = 40, XC = 90, CD = 400, CM = 900). Given a Roman numeral
`s`, convert it to an integer.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- single_pass: a dict of symbol values, one walk over the string; a symbol smaller than its right neighbour is subtracted.
Validation: raise TypeError when s is not a string; raise ValueError when it
is empty or has a character other than I, V, X, L, C, D, M.
Run the tests: pytest roman-to-integer -k revisit -v

Approach 1: Single pass with a value map | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def romanToInt_single_pass(self, s: str) -> int:
        """Approach 1: Single pass with a value map."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(s: str) -> None:
        # TODO: write the validation here, then call self._validate(...) first in each method
        raise NotImplementedError
