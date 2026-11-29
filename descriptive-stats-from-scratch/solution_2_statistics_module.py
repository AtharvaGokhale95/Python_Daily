"""
Descriptive Stats from Scratch | Approach 2: The statistics module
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

Idea: TODO (statistics.mean, statistics.median, min(statistics.multimode(data)), statistics.stdev (sample) / statistics.pstdev (population), and statistics.quantiles(data, n=100, method='inclusive') for percentile (q = 0 and q = 100 are the min and the max))
Time: O(?) | Space: O(?)
"""


import statistics  # noqa: F401  (approach 2 uses it)


class Solution:
    def mean(self, data: list[float]) -> float:
        """Return the arithmetic mean of data."""
        self._validate(data)
        # TODO: write your solution here
        raise NotImplementedError

    def median(self, data: list[float]) -> float:
        """Return the median of data (the mean of the two middle values when n is even)."""
        self._validate(data)
        # TODO: write your solution here
        raise NotImplementedError

    def mode(self, data: list[float]):
        """Return the most frequent value; on a tie, the smallest of the tied values."""
        self._validate(data)
        # TODO: write your solution here
        raise NotImplementedError

    def std(self, data: list[float], sample: bool = True) -> float:
        """Return the standard deviation: sample (n - 1) by default, population (n) if sample=False."""
        self._validate(data)
        # TODO: write your solution here (sample=True with fewer than 2 values must raise ValueError)
        raise NotImplementedError

    def percentile(self, data: list[float], q: int) -> float:
        """Return the q-th percentile (q = 0..100) with linear interpolation."""
        self._validate(data)
        self._validate_q(q)
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(data: list[float]) -> None:
        if not isinstance(data, list):
            raise TypeError(f"data must be a list, got {type(data).__name__}")
        if not all(isinstance(x, (int, float)) for x in data):
            raise TypeError("Every element in data must be an int or a float")
        if len(data) == 0:
            raise ValueError("data must not be empty")

    @staticmethod
    def _validate_q(q: int) -> None:
        if not isinstance(q, int):
            raise TypeError(f"q must be an int, got {type(q).__name__}")
        if not 0 <= q <= 100:
            raise ValueError(f"q must be between 0 and 100, got {q}")
