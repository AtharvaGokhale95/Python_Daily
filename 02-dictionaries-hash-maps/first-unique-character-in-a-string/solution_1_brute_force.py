"""
First Unique Character in a String | Approach 1: Brute force (count each character)
Topic: Dictionaries | Difficulty: Easy
https://leetcode.com/problems/first-unique-character-in-a-string/

Given a string `s`, find the first character that appears exactly once and
return its index. If there is no such character, return -1.
Example: s = "leetcode" -> 0 ("l"); s = "loveleetcode" -> 2 ("v");
s = "aabb" -> -1.

Rules for every approach:
- The comparison is case-sensitive ("a" and "A" are different characters) and
  any character is allowed (letters, digits, spaces, punctuation).
- An empty string returns -1 (there is no character at all).
- A non-str argument raises TypeError.

Idea: TODO (for each index, check whether the same character shows up anywhere else in the string; the first index where it does not is the answer)
Time: O(?) | Space: O(?)
"""


class Solution:
    def firstUniqChar(self, s: str) -> int:
        """Return the index of the first character of s that appears only once.

        Args:
            s (str): The string to search (may be empty).

        Raises:
            TypeError: s is not a str.

        Returns:
            The index of the first character that occurs exactly once in s,
            or -1 if every character repeats (or s is empty).
        """
        self._validate(s)
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(s: str) -> None:
        if not isinstance(s, str):
            raise TypeError(f"s must be a str, got {type(s).__name__}")


if __name__ == "__main__":
    s = Solution()
    print(s.firstUniqChar("leetcode"))   # 0
    print(s.firstUniqChar("loveleetcode"))   # 2
    print(s.firstUniqChar("aabb"))   # -1
