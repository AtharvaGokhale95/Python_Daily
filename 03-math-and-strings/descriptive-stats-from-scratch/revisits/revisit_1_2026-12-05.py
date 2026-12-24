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

Approach 1: From scratch (loops and sorted) | Time: O(n log n) (sorting in median and percentile; the others O(n)) | Space: O(n) | Result: needed help
Approach 2: The statistics module | Time: O(n log n) (median and quantiles sort; the others O(n)) | Space: O(n) | Result: needed help
n = number of values in data.
Overall: needed help (done Sat 2026-12-05).
"""

import statistics

class Solution:
    def mean_from_scratch(self, data: list[float]) -> float:
        """Approach 1: From scratch (loops and sorted)."""
        self._validate(data)
        # mean = sum(data)/ len(data)
        # implementing sum(data) from scratch:
        total = 0
        n = len(data)
        for val in data:
            total += val
        return float(total/ n)

    def median_from_scratch(self, data: list[float]) -> float:
        """Approach 1: From scratch (loops and sorted)."""
        self._validate(data)
        # middle value in data after sorting the list
        data_sorted = sorted(data)                                  # sorted in ascending order by default and returns a new list
        
        # calculate following for both conditions:
        # 1. n = len(data_sorted)
        # 2. mid = n // 2 (center value of data)
        n = len(data_sorted)
        mid = n // 2
        
        # if n % 2 == 1 (odd no of values): median = center value
        if n % 2 == 1:
            return float(data_sorted[mid])                          # method expects the return type to be a float
        
        # if n % 2 == 0 (even no of values): median = mean([data_sorted[position - 1], data_sorted[position]]) -> mean of 2 middle values
        elif n % 2 == 0:
            return self.mean_from_scratch([data_sorted[mid], data_sorted[mid - 1]])
            

    def mode_from_scratch(self, data: list[float]):
        """Approach 1: From scratch (loops and sorted)."""
        self._validate(data)
        
        # mode: most frequent value in the list (no need to sort the list)
        # If there is a tie: return the smallest value
        count_dict = {}
        # count and store the occurence of each value in count_dict
        for val in data:
            count_dict[val] = count_dict.get(val, 0) + 1
        
        # we want the most frequent value, if there is a tie, then get the smallest value
        # key parameter in min():
        #   1. -item[1]: tells that we want to first sort on the value in the (key, val) pair
        #   2. item[0]: if there is a tie, then sort on key in ascending order
        #   3. [0]: returns the first element in the (key, value) -> key
        # return min(count_dict.items(), key = lambda item: (-item[1], item[0]))[0]

        # out of all the values in count_dict, find the one with highest value:
        highest_count_value = max(count_dict.values())                                                      # returns the highest count
        # get the key for the highest_count_value; need to iterate over the entire dict
        key_highest_count = [key for key, value in count_dict.items() if value == highest_count_value]
        # if there exists more than 1 key with value == highest_count_value, return min()
        return min(key_highest_count)
        

    def std_from_scratch(self, data: list[float], sample: bool=True) -> float:
        """Approach 1: From scratch (loops and sorted)."""
        self._validate(data)
        
        # SD measures how spread out the data is around its mean
        # A small value means the values cluster near the mean, and a large value means they're scattered
        
        # steps to calculate SD:
        #   1. Find mean, m
        #   2. subtract mean from each value in data to get the deviations: x - m
        #   3. Square each deviation: (x - m)**2 -> removes the sign; deviations above and below the mean would otherwise cancel out to 0
        #   4. Find average of the squares: sum((x - m)**2)/ len(data) -> VARIANCE
        #   5. Calculate squareroot of Variance = SD
        
        # Variations:
        #   1. sample - True/ False
        #       1. sample = True: data is a sample drawn from a bigger group -> divide by (len(data) - 1)
        #       2. sample = False: data is the entire population -> divide by len(data)
        #   2. Count of values in data (n): n = len(data):
        #       1. if n < 2 and sample = True 
        #           1. n = 0: handled by ValueError in _validate() method
        #           2. n = 1: division by (n - 1) will be division by 0: ValueError
        #       2. n > 2 and sample = True
        #           1. divide by (n - 1)
        
        # sample = True
        n = len(data)
        if sample == True and n < 2:
            raise ValueError(f"sample standard deviation needs at least 2 values")
        
        # sample = True and n > 2:
        mean = self.mean_from_scratch(data)
        deviations = [val - mean for val in data]
        squared_deviations = [deviation**2 for deviation in deviations]
        variance = sum(squared_deviations)/ (n - 1 if sample == True else n)
        return variance**0.5

    def percentile_from_scratch(self, data: list[float], q: int) -> float:
        """Approach 1: From scratch (loops and sorted)."""
        self._validate(data)
        self._validate_q(q)
        # percentile answers: "what value has q% of the data at or below it?
        # The 50th percentile is the median, the 25th has about a quarter of the data below it
        # The 0th is the minimum and the 100th is the maximum
        
        # steps to calculate the percentile value that has q% of the data at or below it
        #   1. Sort the data
        #   2. Compute a fractional position in the sorted list, counting from 0th index: 
        #       1. pos = (n - 1) * q / 100
        #       2. why (n - 1): sorted list has indexes 0 to (n - 1) -> so q = 0 lands on idx = 0 and q = 100 on idx = (n - 1) -> percentile spans the list completely
        #       3. Percentile value that has q% of the data at or below: Cross-multiplication: 100 -> (n - 1); q -> x: x = (n - 1) * q/ 100
        #   3. Split data into a whole part and a fraction:
        #       1. lo = int(pos)                # index just below
        #       2. frac = pos - lo              # how far towards the one
        #   4. Interpolate between the neighbors:
        #       1. result = sorted[lo] + frac * (sorted[lo + 1] - sorted[lo])
        #       2. the position is usually not a whole number, so the answer falls between two data points
        #       3. You take a weighted blend based on frac: frac = 0 gives the lower value, frac = 0.5 the midpoint
        
        # 90th percentile is the value that 90% of the data falls at or below
        # Calculate the percentile value that has q% data at or below it
        data_sorted = sorted(data)                                                  # data is sorted in ascending order
        
        # Let's take an example to understand the logic:
        # data = [1, 2, 3, 4, 5, 6] 
        # q = 50 -> Percentile value where 50% data falls at or below it
        
        # length of sorted list:  n = 6
        n = len(data_sorted)
        
        # calculate position: ((6 - 1) * 50)/ 100 = 5 * 50/ 100 = 250/ 100 = 2.5 th idx of the sorted list is the 50th percentile
        pos = (n - 1) * q / 100
        
        # calculate lo: lo will be the integer index just before pos: int(2.5) = 2
        lo = int(pos)
        
        # calculate decimal part: 2.5 - 2 = 0.5
        frac = pos - lo
        
        # calculate hi: hi will be the integer index just after pos: min(3, 5)
        # hi is generally (lo + 1); except q = 100/ pos = n - 1
        hi = min(lo + 1, n - 1)
        
        # The percentile falls somewhere between sorted_data[lo] and sorted_data[hi], and frac says how far along that gap it is
        # result = data_sorted[2] + 0.5 * (data_sorted[3] - data_sorted[2])
        # result = 3 + 0.5 (4 - 3) = 3 + 0.5 * 1 = 3 + 0.5 = 3.5
        return data_sorted[lo] + frac * (data_sorted[hi] - data_sorted[lo])
        


    def mean_statistics_module(self, data: list[float]) -> float:
        """Approach 2: The statistics module."""
        self._validate(data)
        return statistics.fmean(data)                                   # fmean() returns a float and is fater

    def median_statistics_module(self, data: list[float]) -> float:
        """Approach 2: The statistics module."""
        self._validate(data)
        return float(statistics.median(data))                           # method expects the return datatype to be float

    def mode_statistics_module(self, data: list[float]):
        """Approach 2: The statistics module."""
        self._validate(data)
        return min(statistics.multimode(data))                          # multimode returns a list of all values tied for most common

    def std_statistics_module(self, data: list[float], sample: bool=True) -> float:
        """Approach 2: The statistics module."""
        self._validate(data)
        # stdev is the sample standard deviation (divides by n - 1); pstdev is the population standard deviation (divides by n)
        return statistics.stdev(data) if sample else statistics.pstdev(data)

    def percentile_statistics_module(self, data: list[float], q: int) -> float:
        """Approach 2: The statistics module."""
        self._validate(data)
        self._validate_q(q)
        
        # no direct function to calculate the percentile value
        # Use quantiles: returns the cut points that split the data into n equal groups. With n=100 it returns the 99 percentiles, from the 1st to the 99th
        
        if q == 0:
            return float(min(data))                                     # quantiles() has no 0th percentile -> returns the first value in data_sorted
        if q == 100:
            return float(max(data))                                     # quantiles() has no 100th -> returns the max value in data_sorted
        if len(data) == 1:
            return float(data[0])                                       # quantiles() needs 2+ values -> returns the only value in data
        
        # for all other values of q:
        # A quantile is a cut point that splits sorted data into equal-sized groups. Cutting into n groups takes n - 1 cut points
        cuts = statistics.quantiles(data, n = 100, method = 'inclusive')
        # n = 100 gives 99 cuts, one for each percentile from 1 to 99 - cuts is a list of 99 floats. cuts[0] is the 1st percentile, cuts[1] the 2nd, and cuts[98] the 99th
        # we need the q-th percentile, and the list is zero-indexed (the 1st percentile sits at index 0), so the q-th is at index q - 1
        return cuts[q - 1]

    @staticmethod
    def _validate(data: list[float]) -> None:
        if not isinstance(data, list):
            raise TypeError(f"data must be a list, got {type(data).__name__}")
        if not all(isinstance(val, (int, float)) for val in data):
            raise TypeError("all values in data must be float")
        if len(data) == 0:
            raise ValueError("data must not be empty")
            

    @staticmethod
    def _validate_q(q: int) -> None:
        if isinstance(q, bool) or not isinstance(q, int):
            raise TypeError(f" q must be an integer, got {type(q).__name__}")
        # value of q must be between 0 and 100
        if not 0 <= q <= 100:
            raise ValueError(f"q must be between 0 and 100, got {q}") 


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
