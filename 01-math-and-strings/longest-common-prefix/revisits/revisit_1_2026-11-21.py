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

Approach 1: Nested loops (character by character) | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: Shrink with startswith() | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def longestCommonPrefix_nested_loops(self, strs: list[str]) -> str:
        """Approach 1: Nested loops (character by character)."""
        # TODO: write your solution here
        raise NotImplementedError

    def longestCommonPrefix_startswith(self, strs: list[str]) -> str:
        """Approach 2: Shrink with startswith()."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(strs: list[str]) -> None:
        # TODO: write the validation here, then call it first in each method
        raise NotImplementedError


if __name__ == "__main__":
    s = Solution()
    # longestCommonPrefix_nested_loops
    print(repr(s.longestCommonPrefix_nested_loops(["flower", "flow", "flight"])))   # 'fl'
    print(repr(s.longestCommonPrefix_nested_loops(["dog", "racecar", "car"])))   # ''
    # longestCommonPrefix_startswith
    print(repr(s.longestCommonPrefix_startswith(["flower", "flow", "flight"])))   # 'fl'
    print(repr(s.longestCommonPrefix_startswith(["dog", "racecar", "car"])))   # ''
