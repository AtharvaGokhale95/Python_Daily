"""
Valid Anagram | Approach 2: Hash map of counts
Topic: Arrays & Hashing | Difficulty: Easy
https://leetcode.com/problems/valid-anagram/

Given two strings `s` and `t`, return True if `t` is an anagram of `s` (it
uses exactly the same characters, the same number of times, in any order),
and False otherwise.
Example: s = "anagram", t = "nagaram" -> True; s = "rat", t = "car" -> False.

Rules for every approach:
- The comparison is case-sensitive, and either string may be empty.
- A non-string argument raises TypeError.

Idea: TODO (one dict: add 1 for every character of s and subtract 1 for every character of t, then every count must be 0; return False at once if the lengths differ)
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


if __name__ == "__main__":
    s = Solution()
    print(s.isAnagram("anagram", "nagaram"))   # True
    print(s.isAnagram("rat", "car"))   # False
