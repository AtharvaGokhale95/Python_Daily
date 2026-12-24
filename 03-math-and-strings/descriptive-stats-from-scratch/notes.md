# Descriptive Stats from Scratch

**Topic:** Math · **Difficulty:** Easy · Data Python problem (no LeetCode page) · Roadmap #33 · `DS`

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
| 1 | From scratch: loops, `sorted()`, a dict of counts (Day 12) | O(n log n) | O(n) |
| 2 | The `statistics` module (Day 13) | O(n log n) | O(n) |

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

### 2. The `statistics` module
_Idea:_ Python's standard library already has every statistic except percentile-by-rank. `statistics.fmean` for the mean, `statistics.median`, `min(statistics.multimode(data))` for the mode, `statistics.stdev` / `statistics.pstdev` for the sample / population standard deviation, and `statistics.quantiles(data, n=100, method="inclusive")` for percentiles.

**Complexity:** `fmean`, `multimode`, `stdev`, `pstdev` are one pass: O(n). `median` and `quantiles` sort: O(n log n). Extra space O(n) (the sorted copy, the list of 99 cut points).

#### Code walkthrough

| Element | Where | What it does |
|---|---|---|
| `import statistics` | top | Loads the standard-library module; its functions are called as `statistics.<name>(...)`. `# noqa: F401` tells the linter not to warn about an "unused import". |
| `statistics.fmean(data)` | `mean` | Mean as a **float**, faster than `statistics.mean`, which keeps the input type (`mean([1, 2, 3])` gives `2`, an int). |
| `float(statistics.median(data))` | `median` | `median` returns the middle item itself for an odd count (`2`, an int); `float(...)` makes it match the rule "returns a float". |
| `statistics.multimode(data)` | `mode` | A list of **every** most frequent value (`[1, 2]` for a tie). `statistics.mode` returns only the first one it meets, so it can't be trusted for the "smallest" rule. |
| `min(...)` | `mode` | The smallest of the tied values. |
| `statistics.stdev(data) if sample else statistics.pstdev(data)` | `std` | Conditional expression: `stdev` divides by `n - 1`, `pstdev` by `n`. `stdev` with one value raises `StatisticsError`, a subclass of `ValueError`, so `ValueError` is what callers see. |
| `statistics.quantiles(data, n=100, method="inclusive")` | `percentile` | Cuts the data into 100 equal groups and returns the **99 cut points** between them (the 1st to the 99th percentile). `"inclusive"` treats the data as the whole population and interpolates linearly on position `(n - 1) * q / 100`, which is numpy's default. The default `"exclusive"` method gives different numbers. |
| `cuts[q - 1]` | `percentile` | List positions start at 0, so the q-th percentile is at index `q - 1`. |
| `if q == 0: return float(min(data))` | `percentile` | The list has no 0th percentile, and `cuts[-1]` would silently return the 99th (negative index counts from the end). The 0th percentile is the minimum. |
| `if q == 100: return float(max(data))` | `percentile` | `cuts[99]` doesn't exist (`IndexError`); the 100th percentile is the maximum. |
| `if len(data) == 1: return float(data[0])` | `percentile` | `quantiles` needs at least 2 values. |

**Trace for `percentile([1, 2, 3, 4], 25)`:** `quantiles` returns 99 cut points; the inclusive 25th is at position `(4 - 1) * 25 / 100 = 0.75`, so `1 + (2 - 1) * 0.75 = 1.75`, found at `cuts[24]`.

Passes the same reference tests as Approach 1 (72 tests per approach, 145 together with the numpy random check).

#### Submission history (2026-12-01)
- First try: the median of an odd count came back as an int (3 tests), and `percentile` was wrong at the edges: `q = 0` returned the 99th percentile instead of the minimum, `q = 100` raised `IndexError`, and a single value failed because `quantiles` needs 2+ values (6 tests, plus the random numpy comparison). 9 tests failed in all.
- Fix: `float(...)` around `median`, and three early returns for `q == 0`, `q == 100` and one value.

Review notes:
- `statistics.mean`, `fmean`, `median`, `multimode`, `stdev`, `pstdev` and `quantiles` all raise `StatisticsError` for empty data, but `_validate` has already refused an empty list with `ValueError`.
- Library code is the answer to use at work; the from-scratch version is what an interviewer wants to see.

## Revisits

| # | Due day | Done on | Result | Notes |
|--:|---|---|---|---|
| 1 | 2026-12-05 | 2026-12-05 | Needed help | Both approaches (from scratch with loops and `sorted`, and the `statistics` module) were re-solved from a blank file and pass all 300 tests in the folder (150 for the revisit, numpy cross-checks included). One slip was corrected before logging: `median_from_scratch` returned `data_sorted[mid]` for an odd count, which is an int for an int list, but the rules say median returns a float (now `float(data_sorted[mid])`). Next revisit: eligible from 2027-01-05 (one calendar month after 2026-12-05); it takes the next free Saturday or Sunday slot in the dashboard queue. |

## Mistakes / edge cases
- A function's `return` type is part of the rules: returning a list where a value is expected fails every test even when the counting is right.
- `median` of an odd count returns an item of the list, which can be an int; the even case is a float because of `/ 2`.
- Sample vs population: sample divides by `n - 1` and needs 2+ values; population divides by `n` and works for one value (`0.0`).
- Float comparison: use `pytest.approx` in tests; `0.1 + 0.2 + 0.3` is not exactly `0.6`.
- `sorted()` for a copy, never `data.sort()`: the rules say the list is not changed.
- Library edge cases: `quantiles` has no 0th or 100th cut point (a negative index like `cuts[-1]` silently gives the wrong one) and needs 2+ values; `statistics.median` of an odd count returns the item's own type.
- Revisit 1: a function documented to return a float must return a float on every path: the middle element of a list of ints is an int, so wrap it with `float(...)`. The mean branch already gave a float, which hid the problem for even counts.
- Revisit 1: `statistics.quantiles` has no 0th or 100th percentile and needs at least 2 values, so q = 0, q = 100 and a one-element list are handled before calling it.

## Key takeaway
Every statistic is a few lines once you know the definition: sum and count for the mean, the middle of a sorted copy for the median, a dict of counts for the mode, squared distances from the mean for std, and interpolation between two sorted neighbours for percentiles. Read the return rule (value vs list, float vs int) as carefully as the maths. The `statistics` module does all of it in one line each, but check its edge cases (percentiles at 0 and 100, a single value, int vs float results) against your rules.
