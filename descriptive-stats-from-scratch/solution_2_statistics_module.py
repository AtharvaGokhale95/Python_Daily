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

Idea: Let the statistics module do the work. fmean() for the mean, median() for the median (wrapped in float()), min(multimode(data)) for the mode (multimode returns every most frequent value; the smallest wins the tie), stdev() for a sample and pstdev() for a population, and quantiles(data, n=100, method='inclusive') for percentiles (it gives 99 cut points, so q = 0 and q = 100 are the min and the max, and one value is a special case).
Time: O(n log n) (median and quantiles sort; the others O(n)) | Space: O(n)
"""


import statistics  # noqa: F401  (approach 2 uses it)


class Solution:
    def mean(self, data: list[float]) -> float:
        """Return the arithmetic mean of data."""
        self._validate(data)

        # fmean() returns a float and is faster
        return statistics.fmean(data)

    def median(self, data: list[float]) -> float:
        """Return the median of data (the mean of the two middle values when n is even)."""
        self._validate(data)
        return float(statistics.median(data))
        

    def mode(self, data: list[float]):
        """Return the most frequent value; on a tie, the smallest of the tied values."""
        self._validate(data)
        return min(statistics.multimode(data))

    def std(self, data: list[float], sample: bool = True) -> float:
        """Return the standard deviation: sample (n - 1) by default, population (n) if sample=False."""
        self._validate(data)
        return statistics.stdev(data) if sample else statistics.pstdev(data)

    def percentile(self, data: list[float], q: int) -> float:
        """Return the q-th percentile (q = 0..100) with linear interpolation."""
        self._validate(data)
        self._validate_q(q)

        if q == 0:
            return float(min(data))                                     # quantiles() has no 0th percentile
        if q == 100:
            return float(max(data))                                     # ... and no 100th
        if len(data) == 1:
            return float(data[0])                                       # quantiles() needs 2+ values
        cuts = statistics.quantiles(data, n=100, method="inclusive")
        return cuts[q - 1]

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


if __name__ == "__main__":
    s = Solution()
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    print(s.mean(data))   # 5.0
    print(s.median(data))   # 4.5
    print(s.mode(data))   # 4
    print(s.std(data))   # 2.138089935299395
    print(s.std(data, sample=False))   # 2.0
    print(s.percentile(data, 50))   # 4.5
