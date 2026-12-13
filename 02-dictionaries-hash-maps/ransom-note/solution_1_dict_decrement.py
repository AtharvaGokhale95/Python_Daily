"""
Ransom Note | Approach 1: Dict count and decrement
Topic: Dictionaries | Difficulty: Easy
https://leetcode.com/problems/ransom-note/

Given two strings `ransomNote` and `magazine`, return True if `ransomNote` can
be built from the letters of `magazine`, False otherwise. Each letter in
`magazine` can be used only once.
Example: ransomNote = "aa", magazine = "aab" -> True; ransomNote = "aa",
magazine = "ab" -> False (there is only one "a").

Rules for every approach:
- Do not change the two strings (strings can't change, but don't rely on a
  trick that only works for lower-case letters without checking first).
- An empty ransomNote is always True (nothing to build); an empty magazine
  only works for an empty ransomNote.
- Both strings may contain only the lower-case letters a-z; any other
  character raises ValueError. A non-str argument raises TypeError.

Idea: Count every letter of the magazine in a defaultdict(int) (letter -> how many are available). Then walk through ransomNote: if a letter's count is 0 it is missing or used up, so return False; otherwise subtract 1 for that use. If the loop finishes, every letter was matched, so return True.
Time: O(m + n) | Space: O(1)
"""

from collections import defaultdict


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        """Return True if ransomNote can be built from the letters of magazine.

        Args:
            ransomNote (str): The letters we need (a-z only; may be empty).
            magazine (str): The letters we have (a-z only; may be empty).

        Raises:
            TypeError: an argument is not a str.
            ValueError: an argument has a character that is not a-z.

        Returns:
            True if every letter of ransomNote can be matched to its own
            letter in magazine, otherwise False.
        """
        self._validate(ransomNote, magazine)
        
        # Go through the magazine and build a dictionary of char -> how many times it appears
        dict_magazine = defaultdict(int)
        
        for ch in magazine:
            dict_magazine[ch] += 1
        
        for ch in ransomNote:
            # if the first char in ransomNote itself is not in magazine, then immediately return False
            if dict_magazine[ch] == 0:
                return False
            
            # if the char is in magazine, reduce the count
            dict_magazine[ch] -= 1
        
        # if False is not returned for any char in ransomNote, finally True will be returned
        return True
            

    @staticmethod
    def _validate(ransomNote: str, magazine: str) -> None:
        for name, value in (("ransomNote", ransomNote), ("magazine", magazine)):
            if not isinstance(value, str):
                raise TypeError(f"{name} must be a str, got {type(value).__name__}")
            if not all("a" <= ch <= "z" for ch in value):
                raise ValueError(f"{name} may only contain the letters a-z")


if __name__ == "__main__":
    s = Solution()
    print(s.canConstruct("aa", "aab"))   # True
    print(s.canConstruct("aa", "ab"))   # False
