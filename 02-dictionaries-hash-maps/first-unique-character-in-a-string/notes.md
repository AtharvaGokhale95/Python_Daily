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
| 2 | Dict count and second pass (Day 24) | O(n) | O(k) |
| 3 | `Counter` and second pass (Day 25) | O(n) | O(k) |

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

### 2. Dict count and second pass
_Idea:_ Pass 1 walks the string and counts every character in a dict (`counts[ch] = counts.get(ch, 0) + 1`). Pass 2 walks the string again in its original order with `enumerate()` and returns the first index whose character has a count of 1; if none does, return `-1`. The dict answers "how many times does this character appear?" in O(1), so the second pass never rescans the string.

**Complexity:** two passes over the string, each dict lookup or update O(1) on average: O(n) time. The dict holds one entry per distinct character: O(k) space (k is at most n, but also at most the alphabet size, so for letters it is O(1)). Timing: a 4,000,000-character string in 0.61 s, where approach 1 needed 3.4 s for just 10,000.

#### Code walkthrough: Approach 2

| Element | What it does |
|---|---|
| `counts : dict[str, int] = {}` | Creates an empty dict. `counts : dict[str, int]` is a **type hint** ("keys are str, values are int"); Python ignores it when running, it only documents the variable. |
| `for ch in s:` | Looping over a string gives one character at a time. |
| `counts.get(ch, 0)` | Reads the count for `ch`, or `0` if `ch` is not a key yet, so a first sighting does not raise `KeyError`. |
| `counts[ch] = counts.get(ch, 0) + 1` | Stores the old count plus 1 back under `ch`. |
| `for idx, ch in enumerate(s):` | `enumerate(s)` yields `(index, character)` pairs; `idx, ch` **unpacks** each pair into two variables. |
| `if counts[ch] == 1: return idx` | `[ch]` reads the count (safe here: every character of `s` was counted in pass 1). A count of 1 means `ch` appears once; `return idx` ends the function at once with the first such index, because pass 2 goes left to right. |
| `return -1` (after the loop) | Reached only when no character had a count of 1 (or `s` is empty, so both loops never run). |
| `self._validate(s)` | Runs the type check first, so a list, bytes or tuple raises `TypeError` instead of being looped over like a string. |
| `isinstance(s, str)` / `raise TypeError(f"...")` | `isinstance` is `True` if `s` is a `str`; `not` flips it so the `raise` runs for anything else; `TypeError` means the wrong type. `{type(s).__name__}` inside the f-string inserts the type's name, e.g. `list`. |
| `@staticmethod` | A method that doesn't use `self`; it is still called as `self._validate(...)`. |

**Trace for `"loveleetcode"`:** pass 1 counts `{'l': 2, 'o': 2, 'v': 1, 'e': 4, 't': 1, 'c': 1, 'd': 1}`. Pass 2: index 0 `l` → 2, index 1 `o` → 2, index 2 `v` → 1 → return `2`.

**Tests:** passes all 29 of Claude's reference tests. The first submission left out `self._validate(s)`: `None` and `5` still raised `TypeError` by accident (from the `for` loop), but a list, bytes and a tuple were looped over like strings and returned `0`, so 3 bad-input tests failed. After adding the call all 29 pass.

Review notes:
- Correct and clearly commented, and the two-pass structure is the standard answer: counting first is what makes "first unique" easy, because pass 2 can use the original order.
- Why two passes? A single pass cannot know whether a character will appear again later, so the full counts must exist before the first answer can be trusted.
- The dict preserves insertion order (Python 3.7+), so you could also loop over `counts.items()` and take the first count of 1, but you would still need the index of that character (e.g. `s.index(ch)`), so walking `s` again is simpler.
- The type hint on `counts` is nice documentation; `defaultdict(int)` or `Counter` (approach 3) would replace the `get(..., 0) + 1` line.

### 3. `Counter` and second pass
_Idea:_ `Counter(s)` counts every character in one call, replacing the hand-written counting loop of approach 2. The second pass is unchanged: walk the string in its original order with `enumerate()` and return the first index whose character has a count of 1; if none does, return `-1`.

**Complexity:** O(n) time and O(k) space, like approach 2. `Counter` does its counting in C, so the first pass is faster; the second pass (a Python loop) now dominates. Timing: a 4,000,000-character string in 0.58 s, against 0.61 s for approach 2.

#### Code walkthrough: Approach 3

| Element | What it does |
|---|---|
| `from collections import Counter` | Imports `Counter`, a dict subclass for counting, from the standard-library `collections` module. |
| `Counter(s)` | Takes any iterable (a string gives its characters) and returns `{character: count}`, e.g. `Counter("loveleetcode")` → `{'l': 2, 'o': 2, 'v': 1, 'e': 4, 't': 1, 'c': 1, 'd': 1}`. |
| `counts[ch]` | Reads the count for `ch`. A `Counter` returns 0 for a missing key instead of raising `KeyError` (it does not add the key). |
| `for idx, ch in enumerate(s):` | `enumerate(s)` yields `(index, character)` pairs; `idx, ch` **unpacks** each pair into two variables. |
| `if counts[ch] == 1: return idx` | The first character with a count of exactly 1 ends the function with its index. |
| `return -1` | Reached only when no character has a count of 1 (or `s` is empty). |
| `self._validate(s)` | Runs the type check first, so a list, bytes or tuple raises `TypeError` instead of being counted like a string. |

**Trace for `"aabb"`:** `Counter` gives `{'a': 2, 'b': 2}`. No index has a count of 1, so the loop ends and the function returns `-1`.

**Tests:** passes all 29 of Claude's reference tests on the first try (the same ones as approach 2, including the 6 non-str inputs and 1,000 random strings checked against a `Counter`).

Review notes:
- Correct, short and with `_validate` called first; `Counter` is the idiomatic choice for counting.
- Because `Counter` counts in C, this is the version to use in practice, and it is also the easiest to read.
- Counting the characters is the only part that changed; the "second pass in the original order" is what makes it the *first* unique character.

## Mistakes / edge cases
- Forgetting `i != j` makes every character match itself, so nothing is ever unique.
- Leaving out `self._validate(s)`: a list, bytes or tuple is iterable, so it is silently treated like a string.
- Returning the character instead of its index (`return s[i]`): the problem asks for the index.
- Forgetting `return -1`: the function would return `None` when every character repeats.

## Key takeaway
Brute force answers "does this character appear anywhere else?" by rescanning the string for every character. Counting once and looking up the count turns that O(n) question into an O(1) one: a dict you fill yourself, or `Counter(s)` in one call.
