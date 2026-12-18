# Ransom Note

**Topic:** Dictionaries · **Difficulty:** Easy · [LeetCode 383](https://leetcode.com/problems/ransom-note/) · Roadmap #27

## Problem
Given two strings `ransomNote` and `magazine`, return `True` if `ransomNote` can be built from the letters of `magazine`, `False` otherwise. Each letter in `magazine` can be used only once.

Examples: `("aa", "aab")` → `True`; `("aa", "ab")` → `False` (only one `"a"`).

Rules: an empty `ransomNote` is always `True`; an empty `magazine` only works for an empty note; both strings may contain only `a`-`z` (anything else raises `ValueError`); a non-str argument raises `TypeError`.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | Dict count and decrement (Day 20) | O(m + n) | O(1) |
| 2 | `Counter` subtraction (Day 21) | O(m + n) | O(1) |
| 3 | `str.count` over the set of letters (Day 21) | O(k * (m + n)) = O(m + n) | O(1) |
| 4 | Fixed 26-slot list (Day 22) | O(m + n) | O(1) |

m = length of `magazine`, n = length of `ransomNote`. The dict has at most 26 keys, so its size does not grow with the input: O(1) extra space.

### 1. Dict count and decrement
_Idea:_ Count how many of each letter the magazine has, then "spend" letters for the note: for each note letter, if its count is 0 the letter is missing or already used up, so return `False`; otherwise subtract 1. Finishing the loop means every note letter was matched.

**Complexity:** one pass over the magazine (O(m)) and one over the note (O(n)); every dict lookup and update is O(1) on average. Timing: a 1,000,000-letter note against a 2,000,000-letter magazine in 0.32 s.

#### Code walkthrough: Approach 1

| Element | What it does |
|---|---|
| `from collections import defaultdict` | Imports `defaultdict` from the standard-library `collections` module. |
| `defaultdict(int)` | A dict that creates a missing key with `int()` = `0` the first time it is read, so `dict_magazine[ch] += 1` works on a letter's first sighting. |
| `for ch in magazine:` | Looping over a string gives one character at a time. |
| `dict_magazine[ch] += 1` | Short for `dict_magazine[ch] = dict_magazine[ch] + 1`: add 1 to that letter's count. |
| `if dict_magazine[ch] == 0: return False` | A count of 0 means the magazine never had this letter or all its copies are used. `return` ends the function at once, so the rest of the note is not checked. (Reading a missing key on a `defaultdict` adds it with 0, which is harmless here.) |
| `dict_magazine[ch] -= 1` | Short for `x = x - 1`: one copy of the letter is now used. |
| `return True` (after the loop) | Reached only when no letter returned `False`. An empty note skips the loop, so it returns `True`. |
| `for name, value in (("ransomNote", ransomNote), ("magazine", magazine)):` | Loops over a tuple of pairs and **unpacks** each pair into `name` and `value`, so the same checks run for both arguments. |
| `isinstance(value, str)` | `True` if `value` is a `str`; `not` flips it so the `raise` runs for anything else. |
| `"a" <= ch <= "z"` | A chained comparison: true when `ch` is between `"a"` and `"z"` in character order, i.e. a lower-case letter. |
| `all("a" <= ch <= "z" for ch in value)` | `all(...)` is `True` if every item of the generator is true (and for an empty string); one bad character makes it `False`. |
| `raise TypeError(f"...")` / `raise ValueError(f"...")` | Stop with an error. `TypeError` means the wrong type, `ValueError` means the right type with an unacceptable value. |
| `f"{name} must be a str, got {type(value).__name__}"` | An f-string: `{...}` is replaced by the value; `type(value).__name__` is the type's name, e.g. `int`. |
| `@staticmethod` | A method that doesn't use `self`; it is still called as `self._validate(...)`. |

**Trace for `("aa", "aab")`:** counts after the magazine loop: `{'a': 2, 'b': 1}`. Note letter `'a'`: count 2 ≠ 0 → count becomes 1. Note letter `'a'` again: count 1 ≠ 0 → count becomes 0. The loop ends → `True`. For `("aa", "ab")`: counts `{'a': 1, 'b': 1}`; the first `'a'` uses the only copy (count 0); the second `'a'` finds 0 → `False`.

**Tests:** passes all 37 of Claude's reference tests (LeetCode examples, reordered and extra letters, one copy short, enough in total but not of one letter, empty strings, all 26 letters, 1,000 repeated letters, `bool` return type, 7 `TypeError` and 8 `ValueError` inputs, 1,000 random pairs checked against a `Counter` subtraction, and a 100,001-letter case). `test_ransom_note.py` is Atharva's to write.

Review notes:
- Correct and clearly commented; stopping at the first missing letter (early `return False`) is exactly right.
- The early `return` is why the validation must run first: otherwise a bad character in the part of the note that is never reached would not raise.
- Gotcha: reading a missing key on a `defaultdict` adds it. Harmless here, but `d.get(ch, 0)` or `ch in d` would not change the dict.

### 2. `Counter` subtraction
_Idea:_ Count the note's letters and the magazine's letters with two `Counter`s, then subtract them. `Counter(note) - Counter(magazine)` works letter by letter ("copies the note needs" minus "copies the magazine has") and keeps only the **positive** results, so what is left is exactly what the magazine is short of. An empty result means nothing is missing: `True`.

**Complexity:** `Counter(...)` reads each string once (in C): O(m) and O(n). The subtraction visits each distinct letter, at most 26: O(1). Space: two Counters of at most 26 keys each, so O(1). Timing: a 1,000,000-letter note against a 2,000,000-letter magazine in 0.20 s, faster than approach 1 because the counting loop runs in C.

#### Code walkthrough: Approach 2

| Element | What it does |
|---|---|
| `from collections import Counter` | Imports `Counter`, a dict subclass for counting. |
| `Counter(magazine)` | Takes any iterable (a string gives its characters) and returns `{letter: count}`, e.g. `Counter("aab")` is `Counter({'a': 2, 'b': 1})`. |
| `count_ransomNote - count_magazine` | `Counter` overloads the `-` operator: for each key it computes `note_count - magazine_count` (a key missing from the magazine counts as 0) and **keeps only results above 0**. Zero and negative results (the magazine has enough or extra) are dropped, and letters that only appear in the magazine are ignored. |
| `missing_letters` | A new `Counter` holding only the letters the magazine is short of, with how many are missing. |
| `not missing_letters` | An empty Counter (or dict, list, string) is falsy, so `not` of it is `True`: nothing is missing. Same as `len(missing_letters) == 0`, which you wrote as the commented alternative. |

The `_validate` method, `for name, value in (...)` unpacking, chained `"a" <= ch <= "z"`, `all(...)`, f-strings and `__main__` block are the same as approach 1 (see its walkthrough).

**Trace for `("aab", "ba")`:** note Counter `{a: 2, b: 1}`, magazine Counter `{b: 1, a: 1}`. `a`: 2 - 1 = 1 (kept); `b`: 1 - 1 = 0 (dropped). `missing_letters` is `Counter({'a': 1})`, which is not empty, so `not missing_letters` is `False`.

**Tests:** passes all 37 of Claude's reference tests on the first try.

Review notes:
- Excellent comments: the worked examples with both outcomes explain the subtraction better than the docs do.
- `Counter - Counter` drops zero and negative counts; `a.subtract(b)` (a method) keeps them. Use the operator here.
- The stored dict gets bigger only with the number of distinct letters (26 here), so the space is O(1) even though two Counters are built.

### 3. `str.count` over the set of letters
_Idea:_ No dict at all. Take each **distinct** letter of the note (`set(ransomNote)`) and ask the strings directly: how many does the note need (`ransomNote.count(ch)`) and how many does the magazine have (`magazine.count(ch)`)? If the magazine has fewer of any letter, return `False`; if no letter is short, return `True`.

**Complexity:** each `.count(ch)` scans a whole string, and it runs once per distinct note letter (k, at most 26), so the work is k * (m + n). Because k is capped at 26 this is still O(m + n), just with a bigger constant; extra space is the set of at most 26 letters: O(1). Timing: a 1,000,000-letter note against a 2,000,000-letter magazine in 0.21 s, faster than approach 1 (0.51 s) because `.count` runs in C. It would be slow for a huge alphabet (e.g. words instead of letters), where k is no longer small.

#### Code walkthrough: Approach 3

| Element | What it does |
|---|---|
| `set(ransomNote)` | Builds a set of the note's distinct characters (`set("aab")` is `{'a', 'b'}`), so each letter is checked once instead of once per copy. A set has no fixed order, which doesn't matter here. |
| `for ch in set(ransomNote):` | Loops over those distinct letters. An empty note gives an empty set, the loop never runs, and the function returns `True`. |
| `ransomNote.count(ch)` | `str.count(sub)` returns how many non-overlapping times `sub` appears in the string; `"aab".count("a")` is `2`, and a missing letter gives `0`. |
| `if ransomNote.count(ch) > magazine.count(ch): return False` | The note needs more copies of `ch` than the magazine has, so it cannot be built; `return` ends the function at once. |
| `return True` (after the loop) | No letter was short. |

The `_validate` method and `__main__` block are the same as in approaches 1 and 2.

**Trace for `("aab", "ba")`:** `set("aab")` is `{a, b}`. For `a`: the note has 2, the magazine has 1, and 2 > 1, so return `False`. (If the loop met `b` first, 1 > 1 is false and it moves on to `a`: the order doesn't change the answer.)

**Tests:** passes all 37 of Claude's reference tests on the first try.

Review notes:
- Clear comments, including the worked example. Good reason given for `set(...)` (check each letter once).
- A letter in the magazine that the note never uses is never looked at, which is exactly right.
- This is the shortest of the three so far, but it only stays fast while the number of distinct items is small; for words it would be O(k * n) with a large k, and the dict approaches would win.

### 4. Fixed 26-slot list
_Idea:_ Replace the dict with a plain list of 26 ints, one slot per letter. The position of a letter is its alphabet index, `ord(ch) - ord('a')` (a = 0, b = 1, ..., z = 25). Add 1 for each magazine letter, then subtract 1 for each note letter; if a slot drops below 0 the magazine ran out of that letter, so return `False`.

**Complexity:** one pass over the magazine and one over the note: O(m + n). The list always has exactly 26 slots, so extra space is O(1). Timing: a 1,000,000-letter note against a 2,000,000-letter magazine in 0.28 s. Timings on the same input: `str.count` 0.17 s, `Counter` 0.21 s, dict 0.26 s, list 0.28 s. They are all close because validation (a Python loop over every character) is a big share of each run; the list version is slowest only because it does extra arithmetic per letter.

#### Code walkthrough: Approach 4

| Element | What it does |
|---|---|
| `[0] * 26` | List repetition: a new list of 26 zeros. Slot `i` will hold the count for the `i`-th letter of the alphabet. (Safe with ints; with a list of lists it would copy the same inner list 26 times.) |
| `ord(ch)` | Returns the character's Unicode code number: `ord('a')` is 97, `ord('z')` is 122. Lower-case letters have consecutive codes. |
| `ord(ch) - ord('a')` | Turns a letter into an index 0-25: `'a'` gives 0, `'c'` gives 2, `'z'` gives 25. |
| `counts[ord(ch) - ord('a')] += 1` | Reads that slot, adds 1 and writes it back: one more copy of this letter available. |
| `counts[...] -= 1` then `if counts[...] < 0: return False` | Spend one copy of the letter; a negative count means we spent more than the magazine had, so the note can't be built. `return` ends the function at once. |
| `return True` (after the loop) | No slot ever went negative. An empty note skips the loop, so it returns `True`. |

The `_validate` method, `for name, value in (...)` unpacking, chained `"a" <= ch <= "z"`, `all(...)`, f-strings and `__main__` block are the same as in approaches 1 to 3.

**Why validation matters here:** with a dict, an unexpected character such as `"A"` or `"é"` would just become another key. In the list, `ord("A") - ord("a")` is -32, which indexes from the END of the list (`counts[-32]` raises `IndexError`, but `ord("Z") - ord("a")` is -7, which would silently use slot 19!). That's why `_validate` rejects everything outside a-z first.

**Trace for `("aa", "ab")`:** after the magazine loop: slot a = 1, slot b = 1. Note letter `a`: slot a goes 1 to 0, not negative. Note letter `a` again: slot a goes 0 to -1, negative, so return `False`.

**Tests:** passes all 37 of Claude's reference tests on the first try.

Review notes:
- Good explanation of `ord` in the comments.
- `ord(ch) - ord('a')` is computed three times in the second loop. Store it once, `i = ord(ch) - ord('a')`, then use `counts[i]`: shorter and slightly faster.
- This approach only works because the alphabet is small and fixed. For words or arbitrary characters you would use a dict (approaches 1 or 2).

## Mistakes / edge cases
- Comparing only the sets of letters (`set(note) <= set(magazine)`) ignores counts: `("aa", "ab")` would wrongly return `True`.
- Comparing the *total* lengths is not enough either: `("aab", "abbb")` has enough letters in total but only one `a`.
- An empty note must return `True` even with an empty magazine.

## Key takeaway
All four approaches count letters; they differ in the container: a `defaultdict` (flexible), `Counter` subtraction (shortest, built-in), `str.count` (no container, fast for a tiny alphabet) and a 26-slot list (fixed alphabet, no hashing). Pick the dict or `Counter` when the keys are not a small fixed set.

"Can I build X from Y" is a counting question: build a letter-to-count dict for what you have, then spend from it and stop at the first letter that is missing or at 0.
