"""
Add Binary | Approach 4: Carry by counting the 1s (no int conversion)
Topic: Math | Difficulty: Easy
https://leetcode.com/problems/add-binary/

Given two binary strings `a` and `b`, return their sum as a binary string.
Example: a = "11", b = "1" -> "100"; a = "1010", b = "1011" -> "10101"

Idea: TODO (pad both strings with zfill; for each column from the right, count how many of the three values (bit of a, bit of b, carry) are "1" using comparisons such as a[i] == "1", never int(); the count 0, 1, 2 or 3 decides the digit to write and the new carry)
Time: O(?) | Space: O(?)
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
        # TODO: write your solution here
        raise NotImplementedError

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
