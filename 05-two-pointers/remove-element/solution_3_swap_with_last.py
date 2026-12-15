"""
Remove Element | Approach 3: Overwrite with the last element
Topic: Two Pointers | Difficulty: Easy
https://leetcode.com/problems/remove-element/

Given an integer list `nums` and an integer `val`, remove every occurrence of
`val` from `nums` IN PLACE and return `k`, the number of elements that are not
equal to `val`. The first `k` elements of `nums` must be those elements (their
order does not matter); whatever is left after position `k` is ignored.
Example: nums = [3, 2, 2, 3], val = 3 -> returns 2, and nums[:2] is [2, 2].

Rules for every approach:
- Change the list you were given (the tests look at `nums` afterwards); do
  not just return a new list.
- An empty list returns 0. A non-list, a non-int element or a non-int val
  raises TypeError.

Idea: TODO (keep i = 0 and n = len(nums); if nums[i] == val, overwrite it with nums[n - 1] and shrink n by 1 (do not move i: the new value is unchecked), otherwise i += 1; return n; fewer writes when val is rare, but the order changes)
Time: O(?) | Space: O(?)
"""


class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        """Remove every val from nums in place; return how many elements are left.

        Args:
            nums (list[int]): Integers; may be empty. Changed in place.
            val (int): The value to remove.

        Raises:
            TypeError: nums is not a list of ints, or val is not an int.

        Returns:
            k, the number of elements not equal to val; nums[:k] holds them.
        """
        self._validate(nums, val)
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(nums: list[int], val: int) -> None:
        if not isinstance(nums, list):
            raise TypeError(f"nums must be a list, got {type(nums).__name__}")
        if not all(isinstance(num, int) for num in nums):
            raise TypeError("Every element in nums must be an int")
        if not isinstance(val, int):
            raise TypeError(f"val must be an int, got {type(val).__name__}")


if __name__ == "__main__":
    s = Solution()
    nums = [3, 2, 2, 3]
    k = s.removeElement(nums, 3)
    print(k, nums[:k])   # 2 [2, 2]
