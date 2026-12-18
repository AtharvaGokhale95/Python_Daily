"""
Add Binary | Revisit 1 (Saturday 2026-11-21)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/add-binary/

Given two binary strings `a` and `b`, return their sum as a binary string.
Example: a = "11", b = "1" -> "100"; a = "1010", b = "1011" -> "10101"

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- built_in_conversion: Approach 1, Built-in conversion
- carry: Approach 2, Carry from the right
- carry_without_padding: Approach 3, Carry without padding
- carry_count_ones: Approach 4, Carry by counting the 1s (no int conversion)
Run the tests: pytest 03-math-and-strings/add-binary -k revisit -v

Approach 1: Built-in conversion | Time: O(n + m) | Space: O(n + m) | Result: needed help
Approach 2: Carry from the right | Time: O(n) | Space: O(n) | Result: needed help
Approach 3: Carry without padding | Time: O(max(n, m)) | Space: O(max(n, m)) | Result: needed help
Approach 4: Carry by counting the 1s (no int conversion) | Time: O(n) | Space: O(n) | Result: needed help
n, m = len(a), len(b) (n = max(len(a), len(b)) for the padded versions).
Overall: needed help (done Thu 2026-12-17, logged for the due Saturday 2026-11-21).
"""


class Solution:
    def addBinary_built_in_conversion(self, a: str, b: str) -> str:
        self._validate(a, b)
        """Approach 1: Built-in conversion."""
        # a and b are binary strings
        # To add binary numbers, we need to convert them into decimal numbers and then again convert into binary
        
        # int() parses a binary string to convert into integer
        total = int(a, 2) + int(b, 2)           # total is the integer: addition of a and b
        
        # convert total to binary: bin(total) -> 0bxxxx -> 0b prefix indicates the value is binary -> we need to strip 0b before we return the binary string
        # To strip the 0b -> we return the binary string from the third char [2:]
        return bin(total)[2:]

    def addBinary_carry(self, a: str, b: str) -> str:
        self._validate(a, b)
        """Approach 2: Carry from the right."""
        # We first need to pad both "a" and "b" strings to be of the same length on the left
        # Syntax for zfill: str.zfill(width) -> returns a new string
        width = max(len(a), len(b))
        a_padded, b_padded = a.zfill(width), b.zfill(width)
        
        result = []                         # store individual addition bits
        carry = 0                         # initialized carry to 0
        
        for i in reversed(range(width)):    # iterating from the last digit on the right for both strings
            # each a_padded[i] is str char, to add, need to convert it into int
            total = int(a_padded[i]) + int(b_padded[i]) + carry    # integer addition per column 
            # possible values for total for each i: 0, 1, 2, 3
            # 0 + 0 = 0 (write = carry = 0)
            # 0 + 1 or 1 + 0 = 1 (write = 1, carry = 0)
            # 1 + 1 = 2 (write = 0, carry = 1)
            # 1 + 1 + 1 (carry) = 3 (write = 1, carry = 1)
            
            # write value: 
            write = total % 2
            result.append(str(write))
            
            # carry value:
            carry = total // 2
        
        # if the carry = 1, at for the last i:
        if carry == 1:
            result.append("1")
            
        return "".join(reversed(result))


    def addBinary_carry_without_padding(self, a: str, b: str) -> str:
        """Approach 3: Carry without padding."""
        self._validate(a, b)

        # this approach is without the padding, so need a separate idx for a and b
        i = len(a) - 1      # not using range; so need to subtract 1
        j = len(b) - 1
        
        carry = 0
        result = []
        
        # i and j starts from the right most char of a and b respectively
        # keep going while either string still has digits, or a carry is left over
        while i >= 0 or j >=0 or carry:
            
            # we need to check individually if any string has ran out:
            digit_a = int(a[i]) if i >= 0 else 0
            digit_b = int(b[j]) if j >= 0 else 0
            total = digit_a + digit_b + carry
            
            # Another appraoch: considering a and b separately
            # if i >= 0:
            #     total += int(a[i])
            #     i -= 1
            
            # if j >= 0:
            #     total += int(b[j])
            #     j -= 1
            
            
            # write value: modulus
            write = total % 2
            result.append(str(write))

            # carry value: flat division
            carry = total // 2
            
            i -= 1
            j -= 1
            

        # don't need to check separately for carry as it is handled in the while loop
        return "".join(reversed(result))


    def addBinary_carry_count_ones(self, a: str, b: str) -> str:
        """Approach 4: Carry by counting the 1s (no int conversion)."""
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
        # We iterate on name and value separately to specify which string is not as expected
        for name, value in (('a', a), ("b", b)):
            if not isinstance(value, str):
                raise TypeError(f"{name} must be a string, got {type(value).__name__}")
            if not value:
                raise ValueError(f"{name} must not be empty")
            if not all(ch in "01" for ch in value):
                raise ValueError(f"{name} may only contain 0 and 1, got {value!r}")


if __name__ == "__main__":
    s = Solution()
    # addBinary_built_in_conversion
    print(s.addBinary_built_in_conversion("11", "1"))   # 100
    print(s.addBinary_built_in_conversion("1010", "1011"))   # 10101
    # addBinary_carry
    print(s.addBinary_carry("11", "1"))   # 100
    print(s.addBinary_carry("1010", "1011"))   # 10101
    # # addBinary_carry_without_padding
    # print(s.addBinary_carry_without_padding("11", "1"))   # 100
    # print(s.addBinary_carry_without_padding("1010", "1011"))   # 10101
    # addBinary_carry_count_ones
    print(s.addBinary_carry_count_ones("11", "1"))   # 100
    print(s.addBinary_carry_count_ones("1010", "1011"))   # 10101
