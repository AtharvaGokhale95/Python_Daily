"""
Ransom Note | Approach 3: str.count over the set of letters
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

Idea: Take each distinct letter of the note with set(ransomNote) and compare how many the note needs (ransomNote.count(letter)) with how many the magazine has (magazine.count(letter)). If the magazine has fewer of any letter, return False; if no letter is short, return True. No dict is needed because str.count does the counting.
Time: O(k * (m + n)) = O(m + n) | Space: O(1)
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
        
        # set(ransomNote) gives each distinct letter once, so we check every letter a
        # single time instead of repeating the same check for each duplicate.
        #
        # Logic: for each letter, compare how many the note needs (ransomNote.count)
        # with how many the magazine has (magazine.count). If the magazine has fewer
        # of any letter, the note can't be built -> False. If no letter is short -> True.
        #
        # Example: ransomNote = "aab", magazine = "ba"
        #   set("aab") = {a, b}
        #   a: needs 2, has 1 -> short -> return False
        
        # we do set(ransomNote) to check just distinct characters
        for ch in set(ransomNote):
            if ransomNote.count(ch) > magazine.count(ch):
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
