"""
Two Sum | Revisit 1 (Saturday 2026-11-14)
Topic: Arrays & Hashing | Difficulty: Easy
https://leetcode.com/problems/two-sum/

Given a list of integers `nums` and an integer `target`, return the indices
of the two numbers that add up to `target`. Each input has exactly one
solution, and the same element may not be used twice.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- brute_force: Approach 1, Brute force
- optimized: Approach 2, One-pass hash map
Run the tests: pytest 04-arrays-and-hashing/two-sum -k revisit -v

Approach 1: Brute force | Time: O(n^2) | Space: O(1) | Result: needed help
Approach 2: One-pass hash map | Time: O(n) | Space: O(n) | Result: needed help
Overall: needed help (done Sun 2026-12-13, logged for the due Saturday 2026-11-14).
"""


class Solution:
    def twoSum_brute_force(self, nums: list[int], target: int) -> list[int]:
        """Approach 1: Brute force."""
        self._validate(nums, target) 
        # i should run for the first element to the second last element 
        # as j will run from second element to the last element
        for i in range(len(nums) - 1):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
        raise ValueError(f"No two numbers in nums add up to {target}")

    def twoSum_optimized(self, nums: list[int], target: int) -> list[int]:
        """Approach 2: One-pass hash map."""
        self._validate(nums, target)
        seen: dict[int, int] = {}                   # type hint
        
        for idx, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], idx]      # key: num, value: idx
            
            # if complement is not in seen; store the num in seen
            seen[num] = idx
        
        # if there are no two numbers that adds up to the target:
        raise ValueError(f"No two numbers in nums add up to {target}") 
    
    @staticmethod
    def _validate(nums: list[int], target: int) -> None:
        if not isinstance(nums, list):
            raise TypeError(f"nums must be a list, got {type(nums).__name__}")
        if not all(isinstance(n, int) for n in nums):
            raise TypeError("Every element in nums must be an int")
        if not isinstance(target, int):
            raise TypeError(f"target must be an int, got {type(target).__name__}")

if __name__ == "__main__":
    solution = Solution()
    nums, target = [2, 7, 11, 15], 9
    print(solution.twoSum_brute_force(nums, target))
    print(solution.twoSum_optimized(nums, target))
