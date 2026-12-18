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

Idea: For each index i, scan the whole string with a second index j (skipping j == i). If s[i] equals any other s[j], it repeats, so stop the inner loop and move on; if the inner loop finishes without a match, s[i] is unique and i is the answer. Return -1 if no index is unique.
Time: O(n^2) | Space: O(1)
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
        
        # use 2 for loops
        # 1. Iterate over each charecter in str
        # 2. Inner for loop iterates again over the entire list, except: i == j - checks in both directions
        
        for i in range(len(s)):
            is_unique = True                    # this is set to True for every i
            
            for j in range(len(s)):
                if i != j and s[i] == s[j]:
                    is_unique = False           # updates the is_unique var for that j
                    break                       # moves to next i
            
            # exit the inner loop: For an i, if j completes the entire iteration and is_unique = True
            # That means, s[i] is not found anywhere else in s
            if is_unique:
                return i
        
        # after completing the entire outer loop, if is_unique = False for every i, return -1
        return -1
            
    @staticmethod
    def _validate(s: str) -> None:
        if not isinstance(s, str):
            raise TypeError(f"s must be a str, got {type(s).__name__}")


if __name__ == "__main__":
    s = Solution()
    print(s.firstUniqChar("leetcode"))   # 0
    print(s.firstUniqChar("loveleetcode"))   # 2
    print(s.firstUniqChar("aabb"))   # -1
