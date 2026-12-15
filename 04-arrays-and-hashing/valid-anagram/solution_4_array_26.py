"""
Valid Anagram | Approach 4: Array of 26 counters
Topic: Arrays & Hashing | Difficulty: Easy
https://leetcode.com/problems/valid-anagram/

Given two strings `s` and `t`, return True if `t` is an anagram of `s` (it
uses exactly the same characters, the same number of times, in any order),
and False otherwise.
Example: s = "anagram", t = "nagaram" -> True; s = "rat", t = "car" -> False.

Rules for every approach:
- Either string may be empty.
- A non-string argument raises TypeError.
- THIS approach only accepts a-z: any other character raises ValueError.

Idea: TODO (a list of 26 zeros indexed by ord(ch) - ord('a'): +1 for s, -1 for t, all zero at the end; O(1) space, but only for lowercase a-z, which is why this one also raises ValueError for anything else)
Time: O(?) | Space: O(?)
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """Return True if t is an anagram of s.

        Args:
            s (str): The first string (may be empty).
            t (str): The second string (may be empty).

        Raises:
            TypeError: s or t is not a string.
            ValueError: s or t contains a character other than a-z (this approach
                only has 26 counters).

        Returns:
            True if t has exactly the characters of s, each the same number of
            times; otherwise False.
        """
        self._validate(s, t)
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(s: str, t: str) -> None:
        if not isinstance(s, str):
            raise TypeError(f"s must be a str, got {type(s).__name__}")
        if not isinstance(t, str):
            raise TypeError(f"t must be a str, got {type(t).__name__}")
        if not all("a" <= ch <= "z" for ch in s + t):
            raise ValueError("s and t may only contain the lowercase letters a-z")


if __name__ == "__main__":
    s = Solution()
    print(s.isAnagram("anagram", "nagaram"))   # True
    print(s.isAnagram("rat", "car"))   # False
