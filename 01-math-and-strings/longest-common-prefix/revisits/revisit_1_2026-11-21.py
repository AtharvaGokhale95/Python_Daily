"""
Longest Common Prefix | Revisit 1 (Saturday 2026-11-21)
Topic: Strings | Difficulty: Easy
https://leetcode.com/problems/longest-common-prefix/

Write a function to find the longest common prefix string amongst a list of
strings. If there is no common prefix, return an empty string "".

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- nested_loops: Approach 1, Nested loops (character by character)
- startswith: Approach 2, Shrink with startswith()
Run the tests: pytest 01-math-and-strings/longest-common-prefix -k revisit -v

Approach 1: Nested loops (character by character) | Time: O(n * m) | Space: O(n + m) | Result: needed help
Approach 2: Shrink with startswith() | Time: O(n * m) | Space: O(m) | Result: needed help
n = number of strings, m = length of the shortest string (the common prefix is at most that long).
Overall: needed help (done Tue 2026-12-15, logged for the due Saturday 2026-11-21).
"""


class Solution:
    def longestCommonPrefix_nested_loops(self, strs: list[str]) -> str:
        
        self._validate(strs)
        
        """Approach 1: Nested loops (character by character)."""
        
        if not strs:
            return ""
        
        prefix = ""
        
        # Using the first string in strs for reference and determine the longest common prefix
        # The prefix can't be longer than strs[0], so its indices bound the search
        for i in range(len(strs[0])):
             # the char every other string must match at index i
            current_char = strs[0][i]    # take one element at a time to compare with other strings
            
            # compare against every other string (strs[0] matches itself)
            for string in strs[1 : ]:    # iterating over strs from the second element
                # 1. Need to check if the length of first string is not bigger than the next string in strs
                # 2. Need to check if the ith char in string is same as the current char
                if i >= len(string) or string[i] != current_char:
                    return prefix        # first mismatch ends the prefix, so return what we have
                
            prefix += current_char
        
        # Reaching here means ALL strings matched at index i, so it's safe to extend       
        return prefix
            
            

    def longestCommonPrefix_startswith(self, strs: list[str]) -> str:
        
        self._validate(strs)
        
        """Approach 2: Shrink with startswith()."""
        
        # Assume that the entire first string in strs is the longest common prefix
        prefix = strs[0]
        
        for string in strs[1: ]:        # Loop over the remaining strings starting from the second string
            
            # Until every string in strs[1:] doesn't starts with prefix, we keep removing last character from prefix
            while not string.startswith(prefix):
                prefix = prefix[:-1]    # removes the last character from the prefix  
        return prefix
        
    @staticmethod
    def _validate(strs: list[str]) -> None:
        if not isinstance(strs, list):
            raise TypeError(f"strs must be a list, got {type(strs).__name__}")
        if not all(isinstance(s, str) for s in strs):
            raise TypeError("Every element in strs must be a str")
        if len(strs) == 0:
            raise ValueError("strs must not be empty")


if __name__ == "__main__":
    s = Solution()
    # longestCommonPrefix_nested_loops
    print(repr(s.longestCommonPrefix_nested_loops(["flower", "flow", "flight"])))   # 'fl'
    print(repr(s.longestCommonPrefix_nested_loops(["dog", "racecar", "car"])))   # ''
    # longestCommonPrefix_startswith
    print(repr(s.longestCommonPrefix_startswith(["flower", "flow", "flight"])))   # 'fl'
    print(repr(s.longestCommonPrefix_startswith(["dog", "racecar", "car"])))   # ''
