"""
Two Sum | Revisit 1 of 3, retry (due 2026-11-29)
Topic: Arrays & Hashing | Difficulty: Easy
https://leetcode.com/problems/two-sum/

Given a list of integers `nums` and an integer `target`, return the indices
of the two numbers that add up to `target`, smaller index first. Each input
has exactly one solution, and the same element may not be used twice.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- brute_force: compare every pair.
- hash_map: one pass, remembering the numbers you have already seen.
Validation: raise TypeError when nums is not a list, an element of nums is
not an int, or target is not an int; raise ValueError when nums has fewer than
two numbers or no pair adds up to target.
Run the tests: pytest two-sum -k revisit -v

Approach 1: Brute force | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: Hash map    | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def twoSum_brute_force(self, nums: list[int], target: int) -> list[int]:
        """Approach 1: Brute force."""
        # TODO: write your solution here
        raise NotImplementedError

    def twoSum_hash_map(self, nums: list[int], target: int) -> list[int]:
        """Approach 2: Hash map."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(nums: list[int], target: int) -> None:
        # TODO: write the validation here, then call self._validate(...) first in each method
        raise NotImplementedError
