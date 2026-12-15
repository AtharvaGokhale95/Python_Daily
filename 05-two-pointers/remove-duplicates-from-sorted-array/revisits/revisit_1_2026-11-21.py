"""
Remove Duplicates from Sorted Array | Revisit 1 (Saturday 2026-11-21)
Topic: Two Pointers | Difficulty: Easy
https://leetcode.com/problems/remove-duplicates-from-sorted-array/

Given an integer list `nums` sorted in non-decreasing order, remove the
duplicates so each unique value appears once, keeping their relative order.
This version builds and returns a NEW list; `nums` is left unchanged.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- new_list: Approach 1, New list (not in place)
- two_pointers: Approach 2, Two pointers (in place, sorted)
- in_place_unsorted: Approach 3, In place, unsorted input
Run the tests: pytest 05-two-pointers/remove-duplicates-from-sorted-array -k revisit -v

Approach 1: New list (not in place) | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: Two pointers (in place, sorted) | Time: O(?) | Space: O(?) | Result: TODO
Approach 3: In place, unsorted input | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""


class Solution:
    def removeDuplicates_new_list(self, nums: list[int]) -> list[int]:
        """Approach 1: New list (not in place)."""
        # TODO: write your solution here
        raise NotImplementedError

    def removeDuplicates_two_pointers(self, nums: list[int]) -> list[int]:
        """Approach 2: Two pointers (in place, sorted)."""
        # TODO: write your solution here
        raise NotImplementedError

    def removeDuplicates_in_place_unsorted(self, nums: list[int]) -> list[int]:
        """Approach 3: In place, unsorted input."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(nums: list[int]) -> None:
        # TODO: write the validation here, then call it first in each method
        raise NotImplementedError


if __name__ == "__main__":
    s = Solution()
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    result = s.removeDuplicates_new_list(nums)
    print("removeDuplicates_new_list:", result, nums)
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    result = s.removeDuplicates_two_pointers(nums)
    print("removeDuplicates_two_pointers:", result, nums)
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    result = s.removeDuplicates_in_place_unsorted(nums)
    print("removeDuplicates_in_place_unsorted:", result, nums)
    # new_list returns the new list and leaves nums alone; the in-place ones return k and change nums
