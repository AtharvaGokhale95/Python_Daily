"""
Contains Duplicate | Revisit 1 (Saturday 2026-11-28)
Topic: Arrays & Hashing | Difficulty: Easy
https://leetcode.com/problems/contains-duplicate/

Given an integer list `nums`, return True if any value appears at least
twice in the list, and False if every element is distinct.

Rules for every approach:
- nums must be left unchanged (the tests check this).
- An empty list has no duplicates: return False.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- brute_force: Approach 1, Brute force (compare every pair)
- sorting: Approach 2, Sort, then compare neighbours
- hash_set: Approach 3, Hash set, one pass
- set_length: Approach 4, Set length comparison
Run the tests: pytest 06-arrays-and-hashing/contains-duplicate -k revisit -v

Approach 1: Brute force (compare every pair) | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: Sort, then compare neighbours | Time: O(?) | Space: O(?) | Result: TODO
Approach 3: Hash set, one pass | Time: O(?) | Space: O(?) | Result: TODO
Approach 4: Set length comparison | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def containsDuplicate_brute_force(self, nums: list[int]) -> bool:
        """Approach 1: Brute force (compare every pair)."""
        # TODO: write your solution here
        raise NotImplementedError

    def containsDuplicate_sorting(self, nums: list[int]) -> bool:
        """Approach 2: Sort, then compare neighbours."""
        # TODO: write your solution here
        raise NotImplementedError

    def containsDuplicate_hash_set(self, nums: list[int]) -> bool:
        """Approach 3: Hash set, one pass."""
        # TODO: write your solution here
        raise NotImplementedError

    def containsDuplicate_set_length(self, nums: list[int]) -> bool:
        """Approach 4: Set length comparison."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(nums: list[int]) -> None:
        # TODO: write the validation here, then call it first in each method
        raise NotImplementedError


if __name__ == "__main__":
    s = Solution()
    # containsDuplicate_brute_force
    print(s.containsDuplicate_brute_force([1, 2, 3, 1]))   # True
    print(s.containsDuplicate_brute_force([1, 2, 3, 4]))   # False
    # containsDuplicate_sorting
    print(s.containsDuplicate_sorting([1, 2, 3, 1]))   # True
    print(s.containsDuplicate_sorting([1, 2, 3, 4]))   # False
    # containsDuplicate_hash_set
    print(s.containsDuplicate_hash_set([1, 2, 3, 1]))   # True
    print(s.containsDuplicate_hash_set([1, 2, 3, 4]))   # False
    # containsDuplicate_set_length
    print(s.containsDuplicate_set_length([1, 2, 3, 1]))   # True
    print(s.containsDuplicate_set_length([1, 2, 3, 4]))   # False
