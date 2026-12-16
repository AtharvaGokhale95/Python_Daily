# First Unique Character in a String

**Topic:** Dictionaries · **Difficulty:** Easy · [LeetCode 387](https://leetcode.com/problems/first-unique-character-in-a-string/) · Roadmap #13

## Problem
Given a string `s`, return the index of the first character that appears exactly once, or `-1` if there is none.

Examples: `"leetcode"` → `0` (`"l"`); `"loveleetcode"` → `2` (`"v"`); `"aabb"` → `-1`.

Rules: the comparison is case-sensitive and any character is allowed; an empty string returns `-1`; a non-str argument raises `TypeError`.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | Brute force (count each character) (Day 23) | O(n^2) | O(1) |
| 2 | Dict count and second pass (not done yet) | O(n) | O(k) |
| 3 | `Counter` and second pass (not done yet) | O(n) | O(k) |

n = length of `s`, k = number of distinct characters.

### 1. Brute force (count each character)
_Idea:_ For each index `i`, scan the whole string with a second index `j` (skipping `j == i`). If `s[i]` equals any other `s[j]`, it repeats, so stop the inner loop and move on; if the inner loop finishes without a match, `s[i]` is unique and `i` is the answer. Return `-1` if no index is unique.

**Complexity:** the outer loop runs n times and each inner loop up to n times: O(n^2). Only a few variables are used: O(1) space. Timing: a 5,000-character string where every character repeats takes 0.9 s and a 10,000-character one 3.4 s, so doubling the length quadruples the time. The best case is fast: `"ab" * 500000 + "c"` needs only about three comparisons per index because the first match ends the inner loop.

#### Code walkthrough: Approach 1

| Element | What it does |
|---|---|
| `for i in range(len(s)):` | `len(s)` is the number of characters; `range(n)` gives `0 … n-1`, so `i` is every index of `s`. |
| `is_unique = True` | A flag set to `True` at the start of each `i`: "assume `s[i]` is unique until a copy is found". |
| `for j in range(len(s)):` | The inner loop visits every index again, to compare `s[i]` with every character. |
| `i != j and s[i] == s[j]` | `!=` means "not equal". `i != j` stops a character from matching itself; `s[i]` is the character at index `i`; `==` tests equality; `and` needs both parts to be true. |
| `is_unique = False` | A copy was found, so `s[i]` is not unique. |
| `break` | Leaves the inner loop at once (the rest of the string need not be checked) and continues with the next `i`. |
| `if is_unique: return i` | If the inner loop finished with the flag still `True`, `s[i]` has no copy: `return i` ends the function with the first unique index (the outer loop goes left to right, so it is the first). |
| `return -1` (after the loops) | Reached only when every index found a copy (or `s` is empty, so the loops never run). |
| `isinstance(s, str)` | `True` if `s` is a `str`; `not` flips it so the `raise` runs for anything else. |
| `raise TypeError(f"...")` | Stops with an error; `TypeError` means the wrong type. |
| `f"s must be a str, got {type(s).__name__}"` | An f-string: `{...}` is replaced by the value; `type(s).__name__` is the type's name, e.g. `NoneType`. |
| `@staticmethod` | A method that doesn't use `self`; it is still called as `self._validate(...)`. |

**Trace for `"loveleetcode"`:** `i = 0` (`l`): another `l` at index 3 → not unique. `i = 1` (`o`): another `o` at index 11 → not unique. `i = 2` (`v`): no other `v` → the inner loop finishes with `is_unique` still `True` → return `2`.

**Tests:** passes all 29 of Claude's reference tests (the LeetCode examples, unique at the start, middle and end, characters repeated twice and three times, several uniques, all repeating, empty and one-character strings, case sensitivity, digits, spaces, punctuation, accents and an emoji, 6 non-str inputs, 1,000 random strings checked against a `Counter`, and a 2,001-character string). `test_first_unique_character_in_a_string.py` is Atharva's to write.

Review notes:
- Correct, with clear comments, and it validates first. The `is_unique` flag plus `break` is the right shape for "search every other index".
- Only the first index needs to be compared in order, so scanning left to right gives the *first* unique character without any extra work.
- It is O(n^2): fine for LeetCode's small inputs, too slow for long strings. The next approaches replace the inner loop with a stored count.
- Cheaper brute force: `s.count(s[i]) == 1` does the same inner scan in C (still O(n^2), much faster in practice), and `s.find(ch) == s.rfind(ch)` also works because the first and last position of a unique character are the same.

## Mistakes / edge cases
- Forgetting `i != j` makes every character match itself, so nothing is ever unique.
- Returning the character instead of its index (`return s[i]`): the problem asks for the index.
- Forgetting `return -1`: the function would return `None` when every character repeats.

## Key takeaway
Brute force answers "does this character appear anywhere else?" by rescanning the string for every character. Counting once and looking up the count turns that O(n) question into an O(1) one.
