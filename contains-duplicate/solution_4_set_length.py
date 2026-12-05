"""
Contains Duplicate | Approach 4: Set length comparison
Topic: Arrays & Hashing | Difficulty: Easy
https://leetcode.com/problems/contains-duplicate/

Given an integer list `nums`, return True if any value appears at least
twice in the list, and False if every element is distinct.

Rules for every approach:
- nums must be left unchanged (the tests check this).
- An empty list has no duplicates: return False.

Idea: set(nums) keeps each value once, so it is shorter than nums exactly when some value repeats. Build the set and compare the two lengths: equal means every value is distinct (False), shorter means a duplicate (True).
Time: O(n) | Space: O(n) (the set holds up to n values)
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """Return True if any value appears at least twice in nums.

        Args:
            nums (list[int]): Integers; may be empty. Must not be modified.

        Raises:
            TypeError: nums is not a list of ints.

        Returns:
            True if some value appears two or more times, otherwise False.
        """
        self._validate(nums)
        
        # converted nums into a set where there will be no duplicates
        nums_set = set(nums)
        
        if len(nums) == len(nums_set):
            return False
        return True
        

    @staticmethod
    def _validate(nums: list[int]) -> None:
        if not isinstance(nums, list):
            raise TypeError(f"nums must be a list, got {type(nums).__name__}")
        if not all(isinstance(num, int) for num in nums):
            raise TypeError("Every element in nums must be an int")


if __name__ == "__main__":
    s = Solution()
    print(s.containsDuplicate([1, 2, 3, 1]))   # True
    print(s.containsDuplicate([1, 2, 3, 4]))   # False
