"""
Plus One | Revisit 1 (Saturday 2026-11-21)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/plus-one/

You are given a large integer as a list `digits`, most significant digit
first, with no leading 0s. Add one to the integer and return the resulting
list of digits.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- string_conversion: Approach 1, String conversion
- map: Approach 2, Using map()
- carry: Approach 3, Carry from the right (in place)
Run the tests: pytest 01-math-and-strings/plus-one -k revisit -v

Approach 1: String conversion | Time: O(n) | Space: O(n) | Result: needed help
Approach 2: Using map() | Time: O(n) | Space: O(n) | Result: needed help
Approach 3: Carry from the right (in place) | Time: O(n) | Space: O(1), or O(n) when every digit is 9 | Result: needed help
n = number of digits. Overall: needed help (done Tue 2026-12-15, logged for the due Saturday 2026-11-21).
"""


class Solution:
    def plusOne_string_conversion(self, digits: list[int]) -> list[int]:
        
        self._validate(digits)
        
        """Approach 1: String conversion."""
        # digits is a list: So first we can write it into a string which can be type-casted into int
        digits_str = ""
        for digit in digits:
            digits_str += str(digit)
        
        digits_int = int(digits_str)
        digits_plusOne = digits_int + 1
        
        # Now digits_plusOne is a int which is not iterable
        digits_plusOne_str = str(digits_plusOne)
        
        # We need to return a list: Create an empty list
        result = []
        for digit in digits_plusOne_str:
            result.append(int(digit))
        
        return result

    def plusOne_map(self, digits: list[int]) -> list[int]:
    
        self._validate(digits)
        
        """Approach 2: Using map()."""
        # With this approach we still convert digits into string, then to int, add 1 and again convert into list
        # Instead of using for loop, we use map() function
        # map(function, iterable) applies a function to every item of an iterable and gives back the results
        
        # digits = [1, 2, 3]
        # We first intend to convert digits into string and the convert string into integer using map()
        # map(str, digits) -> returns a lazy iterator: map object
        # Wrap the map lazy iterator object in "".join -> "123"
        digits_int = int("".join(map(str, digits)))
        # digits_int: 123 -> int() only works on string on a number (integer, float)
        
        # Now we need to add 1, convert the int into string so that we can iterate on each element 
        # and then convert the string into a list
        # 1. digits_int + 1: Adds 1 -> 123 + 1 = 124
        # 2. str(digits_int): converts into string -> "124"
        # 3. map(int, str(digits_int + 1)): convert str into int as a lazy iterator
        # 4. We can wrap the lazy iterator obj in list()
        return list(map(int, str(digits_int + 1)))
        
        

    def plusOne_carry(self, digits: list[int]) -> list[int]:
        
        self._validate(digits)
        
        """Approach 3: Carry from the right (in place)."""
        # We need iterate from the right index - so we need reversed()
        for i in reversed(range(len(digits))):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            
            # if the last digit = 9: Update with 0 and carry over 1
            else:                   # we don't again need if, as we have only possible condition: digits[i] == 9
                digits[i] = 0
        
        return [1] + digits         # if all the digits in digits are 9
                

    @staticmethod
    def _validate(digits: list[int]) -> None:
        if not isinstance(digits, list):
            raise TypeError(f"digits must be a list, got {type(digits).__name__}")
        if not all(isinstance(d, int) for d in digits):
            raise TypeError("Every element in digits must be an int")
        if len(digits) == 0:
            raise ValueError("digits must not be empty")
        if not all(0 <= d <= 9 for d in digits):
            raise ValueError("Every digit must be between 0 and 9")


if __name__ == "__main__":
    s = Solution()
    # plusOne_string_conversion
    print(s.plusOne_string_conversion([1, 2, 3]))   # [1, 2, 4]
    print(s.plusOne_string_conversion([9, 9]))   # [1, 0, 0]
    # plusOne_map
    print(s.plusOne_map([1, 2, 3]))   # [1, 2, 4]
    print(s.plusOne_map([9, 9]))   # [1, 0, 0]
    # plusOne_carry
    print(s.plusOne_carry([1, 2, 3]))   # [1, 2, 4]
    print(s.plusOne_carry([9, 9]))   # [1, 0, 0]
