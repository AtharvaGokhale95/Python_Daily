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

Approach 1: Brute force (compare every pair) | Time: O(n^2) | Space: O(1) | Result: clean
Approach 2: Sort, then compare neighbours | Time: O(n log n) | Space: O(n) | Result: clean
Approach 3: Hash set, one pass | Time: O(n) | Space: O(n) | Result: clean
Approach 4: Set length comparison | Time: O(n) | Space: O(n) | Result: clean
Overall: clean (done Sat 2026-11-28).
"""


class Solution:
    def containsDuplicate_brute_force(self, nums: list[int]) -> bool:
        self._validate(nums)
        """Approach 1: Brute force (compare every pair)."""
        
        # 2 for loops:
        # 1. Outer loop: iterates over each idx "i" of nums
        # 2. Inner loop: for each idx; inner loop iterates over the range (i+1, len(nums))
        # we are checking for duplicates 
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False
                    

    def containsDuplicate_sorting(self, nums: list[int]) -> bool:
        self._validate(nums)
        """Approach 2: Sort, then compare neighbours."""
        
        sorted_nums = sorted(nums)              # sorted() returns a new list and leaves the original unchanged
        
        # now the duplicate elements are next to each other
        # even if we find 1 duplicate, we can return True -> check for immediate neighbors
        for i in range(1, len(sorted_nums)):
            if sorted_nums[i] == sorted_nums[i - 1]:
                return True
        return False

    def containsDuplicate_hash_set(self, nums: list[int]) -> bool:
        self._validate(nums)
        """Approach 3: Hash set, one pass."""
        seen = set()
        
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
        

    def containsDuplicate_set_length(self, nums: list[int]) -> bool:
        self._validate(nums)
        """Approach 4: Set length comparison."""
        nums_set = set(nums)                        # contains only unique values from nums
        
        if len(nums_set) == len(nums):
            return False
        return True

    @staticmethod
    def _validate(nums: list[int]) -> None:
        if not isinstance(nums, list):
            raise TypeError(f"nums must be a list, got {type(nums).__name__}")
        if not all(isinstance(num, int) for num in nums):
            raise TypeError(f"Every value in nums must be an int")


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
    # # containsDuplicate_set_length
    print(s.containsDuplicate_set_length([1, 2, 3, 1]))   # True
    print(s.containsDuplicate_set_length([1, 2, 3, 4]))   # False
