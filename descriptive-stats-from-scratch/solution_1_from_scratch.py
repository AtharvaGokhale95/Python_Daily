"""
Descriptive Stats from Scratch | Approach 1: From scratch (loops and sorted)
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

Idea: No statistics module. mean is a loop that adds up the values, divided by the count; median takes the middle of sorted(data) (the mean of the two middle values when the count is even); mode counts each value in a dict and returns the smallest value among those with the highest count; std is the square root of (the sum of squared distances from the mean) / (n - 1 for a sample, n for a population); percentile finds the position (n - 1) * q / 100 in the sorted data and blends the two neighbouring values.
Time: O(n log n) (sorting in median and percentile; the others O(n)) | Space: O(n)
"""

class Solution:
    def mean(self, data: list[float]) -> float:
        """Return the arithmetic mean of data."""
        self._validate(data)
        
        # mean = sum/ n
        n = len(data)
        total = 0 
        for value in data:
            total += value
        return total/ n

    def median(self, data: list[float]) -> float:
        """Return the median of data (the mean of the two middle values when n is even - when data is sorted)."""
        self._validate(data)
        
        # first sort the list
        data_sorted = sorted(data)
        n = len(data_sorted)
        
        # mid// 2: how many whole times 2 fits into n - center value
        mid = n // 2
        
        if n % 2 == 1:          # n is odd
            return float(data_sorted[mid])
        
        # len(data_sorted) returns value which starts counting from 1
        # so n // 2 return the index where right half starts, so the second center value is left of mid
        return ((data_sorted[mid - 1] + data_sorted[mid])/ 2)
            

    def mode(self, data: list[float]):
        """Return the most frequent value; on a tie, the smallest of the tied values."""
        self._validate(data)
        
        # empty dict 
        count = {}
        
        # each value in data is the key, and its count is the value 
        # for eevery unique value in data that gets repeated, its value gets incremented by 1
        for value in data:
            count[value] = count.get(value, 0) + 1
        
        # returns the key with highest value 
        highest = max(count.values())
        
        return min([value for value, c in count.items() if c == highest])
        
        

    def std(self, data: list[float], sample: bool = True) -> float:
        """Return the standard deviation: sample (n - 1) by default, population (n) if sample=False."""
        self._validate(data)
        
        n = len(data)
        if sample and n < 2:
            raise ValueError("sample standard deviation needs at least 2 values")

        mean = sum(data) / n
        squared_diffs = [(x - mean) ** 2 for x in data]                 # distance from the mean, squared
        variance = sum(squared_diffs) / (n - 1 if sample else n)        # n - 1 for a sample, n for a population
        return variance ** 0.5                                          # square root of the variance

    def percentile(self, data: list[float], q: int) -> float:
        """Return the q-th percentile (q = 0..100) with linear interpolation."""
        self._validate(data)
        self._validate_q(q)

        s = sorted(data)                                # sorted copy, so data is not modified
        lo, rem = divmod(q * (len(s) - 1), 100)         # lo = index just below the position
        hi = min(lo + 1, len(s) - 1)                    # index just above (capped at the last one)
        return s[lo] + (s[hi] - s[lo]) * (rem / 100)    # blend the two neighbors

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
