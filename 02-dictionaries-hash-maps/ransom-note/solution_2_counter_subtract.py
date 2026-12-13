"""
Ransom Note | Approach 2: Counter subtraction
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

Idea: Build a Counter of the note's letters and a Counter of the magazine's letters, then subtract: Counter(ransomNote) - Counter(magazine) keeps only the letters (and how many of each) the note needs more of than the magazine has. An empty result means nothing is missing, so return True; any leftover entry means False.
Time: O(m + n) | Space: O(1)
"""

from collections import Counter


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
        
        # A Counter() takes any iterable - We can give a String as an input
        count_magazine = Counter(magazine)
        count_ransomNote = Counter(ransomNote)
        # Counter() returns a subclass of dict
        
        # Counter is a dict subclass that overloads "-""
        # It works key by key, matching entries that have the same key
        # Counter subtraction works key by key: for each letter in count_ransomNote,
        # it computes (copies the note needs) - (copies the magazine has).
        # Only POSITIVE results are kept, so the result holds exactly the letters
        # (and how many of each) the magazine is SHORT of.
        #
        # Example: ransomNote = "aab", magazine = "ba"
        #   count_ransomNote = {a: 2, b: 1}
        #   count_magazine   = {b: 1, a: 1}
        #
        #   a: 2 - 1 =  1  -> kept   (note needs one more 'a' than the magazine has)
        #   b: 1 - 1 =  0  -> dropped (magazine covers it exactly)
        #
        #   char_for_note = {a: 1}   -> not empty -> the note can't be built
        #
        # If magazine = "baa" instead:
        #   a: 2 - 2 = 0 -> dropped, b: 1 - 1 = 0 -> dropped
        #   char_for_note = {}       -> empty -> the note can be built
        #
        # Letters only in the magazine are ignored, and letters only in the note
        # are compared against 0, so they stay in the result (missing letters).
        missing_letters = count_ransomNote - count_magazine
        
        # if missing_letters is empty; that means the magazine had what ransomNote required
        return not missing_letters
        # return len(missing_letters) == 0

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
