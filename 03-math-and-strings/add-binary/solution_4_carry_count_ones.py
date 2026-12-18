"""
Add Binary | Approach 4: Carry by counting the 1s (no int conversion)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/add-binary/

Given two binary strings `a` and `b`, return their sum as a binary string.
Example: a = "11", b = "1" -> "100"; a = "1010", b = "1011" -> "10101"

Idea: Pad both strings with zfill so every column lines up. Going from the right, count how many of the three values in the column (bit of a, bit of b, carry) are "1" using comparisons such as a_padded[i] == "1" (True counts as 1), so int() is never used. An odd count (1 or 3) writes "1"; a count of 2 or more carries "1" to the next column. After the loop, a leftover carry adds a leading "1"; reverse the collected digits.
Time: O(n) where n = max(len(a), len(b)) | Space: O(n) for the padded copies and the result
"""


class Solution:
    def addBinary(self, a: str, b: str) -> str:
        """Return the sum of the binary strings a and b, as a binary string.

        Args:
            a (str): Binary number; non-empty, only the characters 0 and 1.
            b (str): Binary number; non-empty, only the characters 0 and 1.

        Raises:
            TypeError: a or b is not a string.
            ValueError: a or b is empty or contains a character other than 0 and 1.

        Returns:
            a + b written in binary, with no leading zeros (except "0" itself).
        """
        self._validate(a, b)
        # We first need to pad both "a" and "b" strings to be of the same length on the left
        # Syntax for zfill: str.zfill(width) -> returns a new string
        width = max(len(a), len(b))
        a_padded, b_padded = a.zfill(width), b.zfill(width)
        
        result = []                         # store individual addition bits
        carry = "0"                         # initialized carry to 0
        
        # Binary addition rules:
        # 1. 0 + 0 -> write = 0; carry = 0
        # 2. 0 + 1 -> write = 1; carry = 0
        # 3. 1 + 1 -> write = 0; carry = 1
        # 4. 0 + 1 + 1 (carry) -> write = 0; carry =1
        # 5. 1 + 1 + 1 (carry) -> write = 1; carry = 1
        
        # Basically, we need to count the no of 1s in the column -> There are only following 4 possibilities
        # 1. No of 1s: 0 -> write = 0; carry = 0
        # 2. No of 1s: 1 -> write = 1; carry = 0
        # 3. No of 1s: 2 -> write = 0; carry = 1
        # 4. No of 1s: 3 -> write = 1; carry = 1
        
        # Now that both a_padded and b_padded are of same length, we can use the same index for both string
        for idx in reversed(range(width)):
            
            # count 1s in column = idx -> we check if 1 exists at a[idx], b[idx], carry
            ones = (a_padded[idx] == "1") + (b_padded[idx] == "1") + (carry == "1")

            # if ones == 0:
            #     write, carry = "0", "0"
                
            # if ones == 1:
            #     write, carry = "1", "0"
                
            # if ones == 2:
            #     write, carry = "0", "1"
            
            # if ones == 3:
            #     write, carry = "1", "1"
            
            # We can short the above 4 if conditions using:
            
            # 1. No of 1s are odd (1, 3): write = 1
            # 2. No of 1s are even (0, 2): write = 0
            write = "1" if ones % 2 else "0"                    # if ones % 2 != 0 
            
            # 1. No of 1s >= 2 (2, 3): carry = 1
            # 2. No of 1s < 2 (0, 1): carry = 0 
            carry = "1" if ones >= 2 else "0"
            
            
            # for col = idx, append the value for write in result; the value for carry is used for next col
            result.append(write)
        
        # Once we finish iterating the entire lenght of a and b, we now have the final carry and write appended in result
        if carry == "1":
            result.append("1")
        
        return "".join(reversed(result))

    @staticmethod
    def _validate(a: str, b: str) -> None:
        for name, value in (("a", a), ("b", b)):
            if not isinstance(value, str):
                raise TypeError(f"{name} must be a str, got {type(value).__name__}")
            if not value:
                raise ValueError(f"{name} must not be empty")
            if not all(ch in "01" for ch in value):
                raise ValueError(f"{name} may only contain 0 and 1, got {value!r}")


if __name__ == "__main__":
    s = Solution()
    print(s.addBinary("11", "1"))   # 100
    print(s.addBinary("1010", "1011"))   # 10101
