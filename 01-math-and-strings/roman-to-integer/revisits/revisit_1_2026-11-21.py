"""
Roman to Integer | Revisit 1 (Saturday 2026-11-21)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/roman-to-integer/

Roman numerals use seven symbols: I = 1, V = 5, X = 10, L = 50, C = 100,
D = 500, M = 1000. Symbols are usually written largest to smallest, left to
right; a smaller symbol placed before a larger one is subtracted instead
(IV = 4, IX = 9, XL = 40, XC = 90, CD = 400, CM = 900). Given a Roman numeral
`s`, convert it to an integer.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- single_pass: Approach 1, Single pass with a value map
Run the tests: pytest 01-math-and-strings/roman-to-integer -k revisit -v

Approach 1: Single pass with a value map | Time: O(n) | Space: O(1) | Result: needed help
n = length of s (the map has a fixed 7 entries). Overall: needed help (done Tue 2026-12-15, logged for the due Saturday 2026-11-21).
"""


class Solution:
    
    # Create a dictionary with Roman Letter and its corresponding decimal value
    roman_to_decimal = {
        'I' : 1,
        'V' : 5,
        'X' : 10,
        'L' : 50,
        'C' : 100,
        'D' : 500,
        'M' : 1000
    }
    
    def romanToInt_single_pass(self, s: str) -> int:
        
        self._validate(s)
        
        """Approach 1: Single pass with a value map."""
        
        # We need to traverse the string in reverse direction to calculate the decimal value
        # We need to maintain 2 variables to compare current and previous
        # current = 0                                     # Need not initialize
        previous = 0
        result = 0
        for ch in reversed(s):
            current = self.roman_to_decimal[ch]
            if current >= previous:
                result += self.roman_to_decimal[ch]
            
            else:
                result -= self.roman_to_decimal[ch]
            previous = current
        return result
                

    @staticmethod
    def _validate(s: str) -> None:
        if not isinstance(s, str):
            raise TypeError(f"s must be a str, got {type(s).__name__}")
        if len(s) == 0:
            raise ValueError("s must not be empty")
        if not all(ch in "IVXLCDM" for ch in s):
            raise ValueError(f"s may only contain I, V, X, L, C, D, M, got {s!r}")


if __name__ == "__main__":
    s = Solution()
    # romanToInt_single_pass
    print(s.romanToInt_single_pass("III"))   # 3
    print(s.romanToInt_single_pass("LVIII"))   # 58
    print(s.romanToInt_single_pass("MCMXCIV"))   # 1994
