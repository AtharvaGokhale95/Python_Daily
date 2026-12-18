"""
Descriptive Stats from Scratch | Revisit 1 (Saturday 2026-12-05)
Topic: Math | Difficulty: Easy
No LeetCode page (data Python problem, roadmap #10).

Write five statistics functions for a list of numbers (ints or floats), as
methods of Solution:

    mean(data)               arithmetic mean
    median(data)             middle value; the mean of the two middle values
                             when the count is even
    mode(data)               the most frequent value; on a tie, the SMALLEST
                             of the tied values
    std(data, sample=True)   standard deviation: sample (divide by n - 1) by
                             default, population (divide by n) when
                             sample=False
    percentile(data, q)      the q-th percentile, q a whole number 0-100,
                             with linear interpolation between the two
                             closest ranks (numpy's default): position
                             (n - 1) * q / 100 in the sorted data

Rules for every approach:
- data must be a non-empty list of ints/floats; the list is never changed.
- mean, median, std and percentile return a float; mode returns the value.
- std with sample=True needs at least 2 values (ValueError); with one value
  and sample=False it is 0.0.
- q outside 0-100 raises ValueError; a q that is not an int raises TypeError.
- A non-list or a non-number element raises TypeError; an empty list raises
  ValueError.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- from_scratch: Approach 1, From scratch (loops and sorted)
- statistics_module: Approach 2, The statistics module
Run the tests: pytest 03-math-and-strings/descriptive-stats-from-scratch -k revisit -v

Approach 1: From scratch (loops and sorted) | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: The statistics module | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""

import statistics


class Solution:
    def mean_from_scratch(self, data: list[float]) -> float:
        """Approach 1: From scratch (loops and sorted)."""
        # TODO: write your solution here
        raise NotImplementedError

    def median_from_scratch(self, data: list[float]) -> float:
        """Approach 1: From scratch (loops and sorted)."""
        # TODO: write your solution here
        raise NotImplementedError

    def mode_from_scratch(self, data: list[float]):
        """Approach 1: From scratch (loops and sorted)."""
        # TODO: write your solution here
        raise NotImplementedError

    def std_from_scratch(self, data: list[float], sample: bool=True) -> float:
        """Approach 1: From scratch (loops and sorted)."""
        # TODO: write your solution here
        raise NotImplementedError

    def percentile_from_scratch(self, data: list[float], q: int) -> float:
        """Approach 1: From scratch (loops and sorted)."""
        # TODO: write your solution here
        raise NotImplementedError

    def mean_statistics_module(self, data: list[float]) -> float:
        """Approach 2: The statistics module."""
        # TODO: write your solution here
        raise NotImplementedError

    def median_statistics_module(self, data: list[float]) -> float:
        """Approach 2: The statistics module."""
        # TODO: write your solution here
        raise NotImplementedError

    def mode_statistics_module(self, data: list[float]):
        """Approach 2: The statistics module."""
        # TODO: write your solution here
        raise NotImplementedError

    def std_statistics_module(self, data: list[float], sample: bool=True) -> float:
        """Approach 2: The statistics module."""
        # TODO: write your solution here
        raise NotImplementedError

    def percentile_statistics_module(self, data: list[float], q: int) -> float:
        """Approach 2: The statistics module."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(data: list[float]) -> None:
        # TODO: write the validation here, then call it first in each method
        raise NotImplementedError

    @staticmethod
    def _validate_q(q: int) -> None:
        # TODO: write the validation here, then call it first in each method
        raise NotImplementedError


if __name__ == "__main__":
    s = Solution()
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    # from_scratch
    print(s.mean_from_scratch(data))   # 5.0
    print(s.median_from_scratch(data))   # 4.5
    print(s.mode_from_scratch(data))   # 4
    print(s.std_from_scratch(data))   # 2.138089935299395
    print(s.std_from_scratch(data, sample=False))   # 2.0
    print(s.percentile_from_scratch(data, 50))   # 4.5
    # statistics_module
    print(s.mean_statistics_module(data))   # 5.0
    print(s.median_statistics_module(data))   # 4.5
    print(s.mode_statistics_module(data))   # 4
    print(s.std_statistics_module(data))   # 2.138089935299395
    print(s.std_statistics_module(data, sample=False))   # 2.0
    print(s.percentile_statistics_module(data, 50))   # 4.5
