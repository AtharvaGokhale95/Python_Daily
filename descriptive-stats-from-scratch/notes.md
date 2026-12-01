# Descriptive Stats from Scratch

**Topic:** Math · **Difficulty:** Easy · Data Python problem (no LeetCode page) · Roadmap #10 · `DS`

## Problem
Write five statistics functions for a list of numbers (ints or floats), as methods of `Solution`: `mean`, `median`, `mode`, `std` and `percentile`, without the `statistics` module in this approach.

| Function | Rule |
|---|---|
| `mean(data)` | arithmetic mean |
| `median(data)` | middle value; the mean of the two middle values when the count is even |
| `mode(data)` | the most frequent value; on a tie, the **smallest** of the tied values |
| `std(data, sample=True)` | standard deviation, dividing by `n - 1` (sample) or `n` (population, `sample=False`) |
| `percentile(data, q)` | the q-th percentile, `q` a whole number 0–100, linear interpolation (numpy's default) |

Rules in this repo: `data` must be a non-empty list of ints/floats and is never changed; `mean`, `median`, `std`, `percentile` return a float, `mode` returns the value; `std` with `sample=True` needs 2+ values; `q` outside 0–100 raises `ValueError`, a non-int `q` raises `TypeError`; a non-list or non-number element raises `TypeError`, an empty list `ValueError`.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | From scratch: loops, `sorted()`, a dict of counts (Day 17) | O(n log n) | O(n) |
| 2 | The `statistics` module | not started | |

### 1. From scratch (loops and sorted)
_Idea:_ Build each statistic from its definition. `mean` adds the values in a loop and divides by the count. `median` sorts a copy and takes the middle (or the mean of the two middle values). `mode` counts each value in a dict and returns the smallest value that has the highest count. `std` is the square root of the average squared distance from the mean. `percentile` finds a position in the sorted data and blends the two neighbouring values.

**Complexity:** `mean`, `mode`, `std` are one pass: O(n). `median` and `percentile` sort: O(n log n). Extra space is O(n) for the sorted copy or the dict.

#### Code walkthrough

| Element | Where | What it does |
|---|---|---|
| `total = 0` then `for value in data: total += value` | `mean` | A running total; `+=` adds to the variable in place. (`sum(data)` does the same.) |
| `total / n` | `mean` | `/` is true division and always gives a float (`5 / 2` → `2.5`; `//` would round down). |
| `sorted(data)` | `median`, `percentile` | A **new** sorted list; `data` stays untouched (`list.sort()` would change it). |
| `mid = n // 2` | `median` | `//` is integer division. For odd `n` it is the middle index (`5 // 2` → `2`); for even `n` it is the index where the right half starts. |
| `n % 2 == 1` | `median` | `%` is the remainder: odd counts leave 1. |
| `float(data_sorted[mid])` | `median` | Odd case: the middle item may be an int; `float()` makes it a float as the rules say. |
| `(data_sorted[mid - 1] + data_sorted[mid]) / 2` | `median` | Even case: the two middle values (indexes `mid - 1` and `mid`) averaged. |
| `count = {}` | `mode` | An empty dict (`{}` is a dict, not a set). Each distinct value becomes a key, its number of appearances the value. |
| `count.get(value, 0) + 1` | `mode` | `.get(key, default)` returns the stored count, or `0` when the key is new, so no `if value in count` check is needed. |
| `max(count.values())` | `mode` | `.values()` is the counts only; `max` gives the highest count. |
| `[value for value, c in count.items() if c == highest]` | `mode` | List comprehension. `.items()` yields `(key, count)` pairs, unpacked into `value, c`; `if` keeps only the values whose count equals the highest. |
| `min([...])` | `mode` | The tie rule: of all the most frequent values, return the smallest. Without the `min` the function returned a list, which is why the first version failed. |
| `if sample and n < 2: raise ValueError(...)` | `std` | A sample standard deviation divides by `n - 1`, which is `0` for one value, so it is refused. `raise` stops the function with an error. |
| `(x - mean) ** 2 for x in data` | `std` | `**` is "to the power of"; each distance from the mean squared, so negatives and positives don't cancel. |
| `n - 1 if sample else n` | `std` | Conditional expression picking the divisor: `n - 1` for a sample, `n` for a population. |
| `variance ** 0.5` | `std` | Square root as a power of one half (same as `math.sqrt`). |
| `divmod(q * (len(s) - 1), 100)` | `percentile` | Returns `(quotient, remainder)` at once. The position in the sorted data is `(n - 1) * q / 100`; the quotient `lo` is the index just below it, the remainder `rem` is how many hundredths of the way to the next index. Keeping it in whole numbers avoids float rounding in the index. |
| `hi = min(lo + 1, len(s) - 1)` | `percentile` | The next index, capped at the last one (for `q = 100`, `lo` is already the last index). |
| `s[lo] + (s[hi] - s[lo]) * (rem / 100)` | `percentile` | Linear interpolation: start at the lower value and add the fraction `rem / 100` of the gap to the upper one. |
| `_validate`, `_validate_q` | helpers | `@staticmethod` = a function in the class that doesn't use `self`. `isinstance(x, (int, float))` accepts either type; `all(... for x in data)` is true only if every item passes. `raise TypeError(...)` / `raise ValueError(...)`: wrong type vs right type with a bad value. |
| `f"... {type(data).__name__}"` | `_validate` | f-string; `type(data).__name__` puts the type's name in the message. |

**Trace for `percentile([1, 2, 3, 4], 25)`:** `n = 4`, `q * (n - 1) = 75`, `divmod(75, 100)` → `lo = 0`, `rem = 75`; `hi = 1`; result `1 + (2 - 1) * 0.75 = 1.75`.

**Test cases** (Claude's reference tests, kept outside the repo; `test_descriptive_stats_from_scratch.py` is Atharva's to write)
- mean: basic, single, negatives, floats, two, a 100,000-value list.
- median: odd unsorted, even unsorted, single, two, duplicates, negatives, floats.
- mode: clear winner, tie (smallest wins), all distinct (smallest wins), negative tie, floats, single.
- std: the known list `[2, 4, 4, 4, 5, 5, 7, 9]` (population `2.0`, sample `2.138…`), a constant list (`0.0`), two values, one value (`sample=False` gives `0.0`, `sample=True` raises `ValueError`).
- percentile: `q` of 0, 100, 50, 25 (exact rank and interpolated), 90, unsorted input, one value, two values.
- Bad input: empty list, `None`, tuple, string, string or `None` inside the list; bad `q` (-1, 101, `50.5`, `"50"`, `None`).
- The input list is never modified, and 300 random lists match numpy.
All 73 tests pass for this approach.

#### Submission history (2026-11-30)
- First try: `mode` returned a **list** (`[2]` instead of `2`), so the tie rule was never applied (6 tests failed), and `median` returned an int for an odd count (`7` instead of `7.0`, 3 tests failed).
- Fix: `min([...])` around the comprehension in `mode`, `float(...)` in the odd case of `median`, and the duplicated validation lines in `percentile` removed.

## Mistakes / edge cases
- A function's `return` type is part of the rules: returning a list where a value is expected fails every test even when the counting is right.
- `median` of an odd count returns an item of the list, which can be an int; the even case is a float because of `/ 2`.
- Sample vs population: sample divides by `n - 1` and needs 2+ values; population divides by `n` and works for one value (`0.0`).
- Float comparison: use `pytest.approx` in tests; `0.1 + 0.2 + 0.3` is not exactly `0.6`.
- `sorted()` for a copy, never `data.sort()`: the rules say the list is not changed.

## Key takeaway
Every statistic is a few lines once you know the definition: sum and count for the mean, the middle of a sorted copy for the median, a dict of counts for the mode, squared distances from the mean for std, and interpolation between two sorted neighbours for percentiles. Read the return rule (value vs list, float vs int) as carefully as the maths.
