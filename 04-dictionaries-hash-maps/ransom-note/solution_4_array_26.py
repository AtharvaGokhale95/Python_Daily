"""
Ransom Note | Approach 4: Fixed 26-slot list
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

Idea: Keep a list of 26 ints, one slot per letter, indexed by ord(ch) - ord('a') (a is 0, z is 25). Add 1 to a letter's slot for every magazine letter. Then for every ransomNote letter subtract 1 from its slot; if a slot goes below 0 the magazine has run out of that letter, so return False. If the loop finishes, return True.
Time: O(m + n) | Space: O(1)
"""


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
        
        # creates a list of 26 0's which creates 26 slots, 1 per letter (a - z)
        counts = [0] * 26
        
        # ord(ch) takes a single character and returns its Unicode code number
        # ord('a') = 97
        # ord('z') = 122
        # The lowercase letters have consecutive codes, from 97 for a to 122 for z. 
        # Subtracting ord('a') therefore turns each letter into a 0-25 index
        for ch in magazine:
            counts[ord(ch) - ord('a')] += 1
            
        for ch in ransomNote:
            counts[ord(ch) - ord('a')] -= 1
            if counts[ord(ch) - ord('a')] < 0:
                return False
        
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
