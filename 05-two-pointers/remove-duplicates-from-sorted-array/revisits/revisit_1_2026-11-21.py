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

Approach 1: New list (not in place) | Time: O(n * k) | Space: O(k) | Result: needed help
Approach 2: Two pointers (in place, sorted) | Time: O(n) | Space: O(1) | Result: needed help
Approach 3: In place, unsorted input | Time: O(n) | Space: O(k) | Result: needed help
n = len(nums), k = number of unique values (`num in new_list` scans the list, so approach 1 is O(n * k), O(n^2) when all values differ).
Overall: needed help (done Wed 2026-12-16, logged for the due Saturday 2026-11-21).
"""


class Solution:
    def removeDuplicates_new_list(self, nums: list[int]) -> list[int]:
        self._validate(nums)
        """Approach 1: New list (not in place)."""
        new_list = []
        for num in nums:
            if num in new_list:
                pass
            else:
                new_list.append(num)
        return new_list

    def removeDuplicates_two_pointers(self, nums: list[int]) -> int:
        self._validate(nums)
        """Approach 2: Two pointers (in place, sorted)."""
        if not nums:
            return 0
        # nums is a sorted array
        write_idx = 1                                   # the first element in nums will always be unique
        for read_idx in range(1, len(nums)):
            if nums[read_idx] != nums[read_idx - 1]:
                nums[write_idx] = nums[read_idx]
                write_idx += 1                          # write_idx updates only when we find the next unique num       
        # we need to return the count of unique num: first write_idx elements in nums
        return write_idx

    def removeDuplicates_in_place_unsorted(self, nums: list[int]) -> int:
        self._validate(nums)
        """Approach 3: In place, unsorted input."""
        
        if not nums:
            return 0
        # because this is a non-sorted list, we cannot just check for the [read_idx - 1]th element
        # so we need a set() to maintain unique elements; only for the next unique element, we will update write_idx
        seen = set()
        write_idx = 0
        for num in nums:
            if num not in seen:
                seen.add(num)
                nums[write_idx] = num
                write_idx += 1
        return write_idx

    @staticmethod
    def _validate(nums: list[int]) -> None:
        if not isinstance(nums, list):
            raise TypeError(f"nums must be a list, got {type(nums).__name__}")
        if not all(isinstance(num, int) for num in nums):
            raise TypeError("Every element in nums must be an int")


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
