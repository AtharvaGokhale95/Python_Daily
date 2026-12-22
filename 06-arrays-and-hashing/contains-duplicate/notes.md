# Contains Duplicate

**Topic:** Arrays & Hashing · **Difficulty:** Easy · [Problem link](https://leetcode.com/problems/contains-duplicate/) · LC 217 · Roadmap #51

## Problem
Given an integer list `nums`, return `True` if any value appears at least twice, and `False` if every element is distinct.

Examples: `[1, 2, 3, 1]` → `True`; `[1, 2, 3, 4]` → `False`; `[1, 1, 1, 3, 3, 4, 3, 2, 4, 2]` → `True`.

Rules in this repo: `nums` must be left unchanged, an empty list returns `False`, and a non-list or a non-int element raises `TypeError`. LeetCode's limits are up to 100,000 elements with values from −10⁹ to 10⁹.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | Brute force (Day 9) | O(n²) | O(1) |
| 2 | Sort, then compare neighbours (Day 10) | O(n log n) | O(n) |
| 3 | Hash set, one pass (Day 15) | O(n) | O(n) |
| 4 | Set length comparison (Day 11, solved 12-03, logged on Fri 11-27) | O(n) | O(n) |

### 1. Brute force
_Idea:_ Compare every pair of elements. The outer loop picks an index `i`; the inner loop picks every index `j` **after** it, `range(i + 1, len(nums))`, so each pair is looked at once and no element is compared with itself. The moment `nums[i] == nums[j]`, return `True`. If both loops finish without a match, every element is distinct: return `False`. `nums` isn't sorted, so there is no shortcut: a duplicate can be anywhere.

**Complexity:**
- Time: O(n²). With no duplicate, every pair is compared: n(n − 1) / 2 comparisons (3 for 3 elements, 45 for 10, about 5 billion for 100,000). Best case: the first two values match and it returns after 1 comparison (`_validate` still scans the list once, O(n)).
- Space: O(1) extra: two index variables, no new list or set.
- Measured on a list with no duplicate: n = 1,000 → 12 ms, 2,000 → 44 ms, 4,000 → 201 ms, 8,000 → 884 ms. Doubling n makes it about 4× slower, which is what O(n²) looks like. At 100,000 elements it would take about 2 minutes (extrapolated), so LeetCode's time limit fails it. `len(set(nums))` on the same 100,000 numbers takes about 8 ms. That gap is the reason for Approaches 2–4.
- A duplicate that sits at the very end is as slow as no duplicate (970 ms for n = 8,001): early exit only helps when the match is found early.

#### Code walkthrough: Approach 1

**Structure and syntax**

| Element | Where | What it does |
|---|---|---|
| `def containsDuplicate(self, nums: list[int]) -> bool:` | method | LeetCode's method name. Returns a `bool`; `nums` is only read, never changed. |
| `self._validate(nums)` | first line | Type checks (see below) before any looping. |
| `for i in range(len(nums)):` | outer loop | `i` takes the values `0, 1, ..., n-1`: "the element I'm checking". |
| `for j in range(i + 1, len(nums)):` | inner loop | `range(start, stop)` runs from `start` up to, but not including, `stop`. Starting at `i + 1` means `j` is always to the right of `i` (i < j), so `(i, j)` and `(j, i)` are never both tried and `i` is never compared with itself. |
| `if nums[i] == nums[j]:` | inner loop | Compares the **values** with `==`. |
| `return True` | inside `if` | Leaves both loops **and** the method at once; no need to look at the remaining pairs. |
| `return False` | after the loops | Dedented to the method's level, so it runs only after the outer loop has finished with no match. |
| `for i in range(len(nums))` on an empty or one-element list | | The inner range is empty, so no comparison runs and the method returns `False`. No special case is needed. |
| Comment lines above the loops | | The three-line plan (pairs, return on match, otherwise `False`) written before the code. |

**`_validate`**

| Element | What it does |
|---|---|
| `@staticmethod` | The method uses only its argument, so it needs no `self`. |
| `isinstance(nums, list)` | `TypeError` for a string, tuple, set or `None`. Without it, `"1231"` would loop over characters and return `True` for the repeated `"1"`. |
| `all(isinstance(num, int) for num in nums)` | `TypeError` unless every element is an int; stops at the first bad one. |
| `{type(nums).__name__}` in the message | Names the wrong type, e.g. `got str`. |

**Trace for `nums = [2, 1, 2]` (returns `True`)**

| `i` | `j` | `nums[i]` vs `nums[j]` | Result |
|---|---|---|---|
| 0 | 1 | 2 vs 1 | no match |
| 0 | 2 | 2 vs 2 | match: `return True` |

**Trace for `nums = [1, 2, 3]` (returns `False`)**

| `i` | `j` | `nums[i]` vs `nums[j]` | Result |
|---|---|---|---|
| 0 | 1 | 1 vs 2 | no match |
| 0 | 2 | 1 vs 3 | no match |
| 1 | 2 | 2 vs 3 | no match |
| 2 | (none) | `range(3, 3)` is empty | inner loop doesn't run |
| loop ends | | | `return False` (3 comparisons = 3 × 2 / 2) |

**Test harness** (`test_contains_duplicate.py`, shared by every approach)

| Element | What it does |
|---|---|
| `APPROACHES = approaches(__file__, "containsDuplicate")` | `helpers.py` finds every `solution_*.py` and revisit file and returns their `containsDuplicate` method; unwritten ones are skipped. |
| `SLOW = {"brute_force"}` | Names the O(n²) approach so the 100,000-element test leaves it out. |
| `pytest.param(nums, expected, id="...")` | One test case with a readable name in the output. |
| Two stacked `@pytest.mark.parametrize` | Every approach runs against every case. |
| `solve(list(nums))` | Passes a **copy**, so one case can't change the shared data. |
| `assert solve(...) is expected` | `is` (not `==`) requires a real `True` / `False`; `1 == True` would otherwise pass. |
| `pytest.raises(exc)` | Passes only if the call raises that exception. |
| `test_input_not_modified` | Copies `nums` before the call and compares afterwards. |
| `test_large_input` with `a.style not in SLOW` | 100,000 elements, run for every approach except brute force. |
| `test_random_against_set` | 300 seeded random lists compared with `len(set(nums)) != len(nums)`. |

**Test cases**

| Input `nums` | Expected | What it checks |
|---|---|---|
| `[1, 2, 3, 1]` | `True` | LeetCode example 1 |
| `[1, 2, 3, 4]` | `False` | LeetCode example 2 |
| `[1, 1, 1, 3, 3, 4, 3, 2, 4, 2]` | `True` | LeetCode example 3 |
| `[]` | `False` | Empty list |
| `[5]` | `False` | One element |
| `[7, 7]` | `True` | Smallest duplicate |
| `[1, 2, 3, 4, 5, 5]` / `[4, 4, 1, 2, 3]` | `True` | Duplicate at the end / at the start |
| `[9, 1, 2, 3, 9]` / `[2, 1, 2]` | `True` | Duplicates far apart / not adjacent |
| `[-1, -2, -3, -1]` / `[-1, 1]` | `True` / `False` | Negative duplicate; −1 and 1 differ |
| `[0, 0]` / `[0, 1, 2]` | `True` / `False` | Zeros |
| `[10**9, -10**9, 10**9]` | `True` | Extreme values |
| `[3, 1, 2, 5, 4]` | `False` | Unsorted, all distinct |
| `"1231"`, `None`, `(1, 2, 3)`, `{1, 2, 3}`, `[1, "2"]`, `[1.5, 2.5]` | `TypeError` | Not a list, or a non-int element |
| 3 lists, 1,500 elements, 300 random lists | | Input unchanged; medium size; checked against `set` |

All 27 tests pass for this approach (the 100,000-element test doesn't include it, by design). Also checked against `len(set(nums)) != len(nums)` on 5,000 random lists with no mismatches.

Review notes:
- `range (len(nums))` has a space before the parenthesis; PEP 8 writes `range(len(nums))`.
- The outer loop could stop one earlier, `range(len(nums) - 1)`, because the last `i` has no `j` after it. Harmless as written (an empty inner loop).
- `_validate` accepts `True` / `False` as ints (`bool` is a subclass of `int`), so `[True, 1]` returns `True`. Fine for this problem.

### 2. Sort, then compare neighbours
_Idea:_ Duplicates are hard to spot in an unordered list, but easy once the list is sorted: equal values end up next to each other. Sort a **copy** (`sorted(nums)`), then walk through it comparing each value with the one before it. The first equal pair means a duplicate; if the walk ends without one, every value is distinct.

**Complexity:** n = `len(nums)`. Sorting is O(n log n) (Python's sort is Timsort), and the walk is O(n), so O(n log n) overall. `sorted()` builds a second list of n items, so O(n) extra space. Timing (best of 3, all values distinct): 100,000 shuffled values 0.06 s, 1,000,000 shuffled values 0.89 s; the same values already in order take 0.03 s and 0.32 s, because Timsort is fast on data that is already sorted (about O(n)). Almost all of the time is the sort: `sorted()` alone takes 0.52 s of the 0.89 s.

#### Code walkthrough: Approach 2

**Structure and syntax**

| Element | Where | What it does |
|---|---|---|
| `def containsDuplicate(self, nums: list[int]) -> bool:` | method | LeetCode's method name. `nums: list[int]` and `-> bool` are type hints: documentation only, Python does not enforce them (that is why `_validate` checks). |
| `"""Return True if ..."""` | first statement | A docstring: it is the **first statement** of the method, so Python stores it as the method's documentation (`help(...)`). |
| `self._validate(nums)` | first line of the body | Rejects bad input before any work (see below). |
| `if not nums:` | empty check | `not nums` is `True` for an empty list (empty containers are falsy). |
| `return False` | empty check | An empty list has no duplicates. A `return` leaves the method immediately. |
| `sorted_nums = sorted(nums)` | sort | `sorted(iterable)` returns a **new** sorted list and never changes its argument. Compare `nums.sort()`, which sorts the list in place, returns `None`, and would break the "leave `nums` unchanged" rule. |
| `for i in range(1, len(sorted_nums)):` | loop | `range(1, n)` gives `1, 2, ..., n - 1`: start at the second element, because the first one has nothing before it. For a one-element list the range is empty, so the loop body never runs. |
| `sorted_nums[i] == sorted_nums[i - 1]` | loop body | `[i - 1]` is the element just before `i`. `==` asks "are the values equal?" (a single `=` would assign). |
| `return True` | inside the `if` | Stops at the first equal pair; the rest of the list is never looked at. |
| `return False` | after the loop | Reached only if the loop finished without finding an equal pair. |
| `# ...` | comments | Everything after `#` on a line is ignored by Python. |

**Trace for `nums = [3, 1, 2, 3]`**

| Step | Value |
|---|---|
| `sorted(nums)` | `[1, 2, 3, 3]` (`nums` is still `[3, 1, 2, 3]`) |
| `i = 1` | `2 == 1`? no |
| `i = 2` | `3 == 2`? no |
| `i = 3` | `3 == 3`? **yes** → `return True` |

**`_validate`**

| Element | What it does |
|---|---|
| `@staticmethod` | The method takes no `self`: it only looks at its argument. It is called as `self._validate(nums)`, which still works. The leading `_` is a convention for "internal helper". |
| `isinstance(nums, list)` | `True` if `nums` is a list (or a subclass). A string, tuple, set or `None` fails → `TypeError`. |
| `f"nums must be a list, got {type(nums).__name__}"` | An f-string: `{...}` is replaced by the value of the expression inside. `type(nums).__name__` is the type's name as text, e.g. `'str'`. |
| `all(isinstance(num, int) for num in nums)` | `all()` is `True` if every item is truthy. The `for` expression inside is a generator: it produces one `True`/`False` per element, and `all()` stops at the first `False`. A float or string element → `TypeError`. |
| `raise TypeError(...)` | Stops the method and signals the error to the caller. `TypeError` is Python's "wrong kind of value" error. |
| Order | The list check runs first so that `all(... for num in nums)` is never run on something that is not a list. |

**Tests:** `test_contains_duplicate.py` is shared by every approach, so the harness and the test-case table under Approach 1 apply unchanged. What matters most for this approach: `test_input_not_modified` (it rejects `nums.sort()`), `[2, 1, 2]` and `[9, 1, 2, 3, 9]` (duplicates that are not neighbours until the list is sorted), and the 100,000-element test (the sort has to stay fast).

All 28 tests pass for this approach (checked with `python check.py 06-arrays-and-hashing/contains-duplicate/solution_2_sorting.py --all`).

Review notes:
- `if not nums: return False` is correct but not needed: for an empty list `range(1, 0)` is empty, the loop never runs, and the method reaches `return False` anyway. Keeping the explicit check is fine as documentation.
- `sorted()` was the right choice. `nums.sort()` would be O(1) extra space but changes the caller's list, which the tests reject.
- Style nits: `sorted_nums[i -1]` reads better as `[i - 1]`, and the first comment line is indented one space too far.

### 3. Hash set, one pass
_Idea:_ Remember every value seen so far in a set. Before adding a value, ask the set whether it is already there: if yes, that is a duplicate and the answer is `True` immediately; if the loop finishes, every value was distinct.

**Complexity:** one pass over `nums`, and each `in` / `add` on a set is O(1) on average (a set is a hash table): O(n) time. The set can grow to n values: O(n) extra space. It stops at the first repeat, so a duplicate near the front is found almost at once. Timing on 100,000 distinct numbers (worst case, no early exit, best of 3): 30.5 ms against 60.8 ms for sorting.

#### Code walkthrough: Approach 3

| Element | What it does |
|---|---|
| `seen = set()` | An empty set. `{}` would be an empty **dict**, so an empty set has to be written `set()`. |
| `for num in nums:` | Visits each value once, left to right; `nums` itself is never changed. |
| `if num in seen:` | Membership test. On a set it is a hash lookup, O(1) on average; on a list the same `in` would scan the whole list, O(n). |
| `return True` | A repeat was found, so the function ends here without looking at the rest. |
| `seen.add(num)` | Remember this value for the following rounds. Adding a value that is already there does nothing (sets hold each value once). |
| `return False` | After the loop: no value was seen twice. An empty list skips the loop and lands here. |

**Trace for `nums = [1, 2, 3, 1]`**

| `num` | `seen` before | `num in seen`? | Action |
|---|---|---|---|
| 1 | `{}` | no | add → `{1}` |
| 2 | `{1}` | no | add → `{1, 2}` |
| 3 | `{1, 2}` | no | add → `{1, 2, 3}` |
| 1 | `{1, 2, 3}` | yes | `return True` |

**Tests:** passes all 22 tests in `test_contains_duplicate.py` for this approach (89 in all with approaches 1 and 2; approach 4 is skipped until written).

Review notes:
- Clean and idiomatic: this is the version an interviewer expects.
- Trade-off against approach 2: twice as fast here and O(n) instead of O(n log n), and both use O(n) extra memory: the set here, the sorted copy from `sorted()` there (the in-place `nums.sort()` is not allowed because `nums` must stay unchanged).

### 4. Set length comparison
_Idea:_ `set(nums)` keeps each value once. If every value is distinct, the set has as many items as the list; if any value repeats, the set is shorter. So compare the two lengths.

**Complexity:** building the set reads all n values, each insert O(1) on average: O(n) time, O(n) extra space for the set. Unlike approach 3 it never stops early: it always builds the full set. Timing (100,000 distinct numbers, best of 3): 17.2 ms against 31.6 ms for the hash-set loop, because `set(nums)` runs in C while the loop runs in Python. With a duplicate at the very front the loop wins (it stops at once, while `set(nums)` still reads everything); with `_validate` included both are dominated by its O(n) type check.

#### Code walkthrough: Approach 4

| Element | What it does |
|---|---|
| `nums_set = set(nums)` | `set(iterable)` builds a new set from the list; duplicates collapse into one item. `nums` itself is unchanged (a new object is built). |
| `len(nums) == len(nums_set)` | `len()` counts items; equal lengths mean nothing was dropped, so every value was distinct. |
| `return False` / `return True` | Distinct → `False`; otherwise a value repeated → `True`. An empty list gives `len 0 == len 0` → `False`, as the rules say. |

**Trace:** `[1, 2, 3, 1]` → `set` is `{1, 2, 3}` (length 3) vs list length 4 → not equal → `True`. `[1, 2, 3]` → lengths 3 and 3 → `False`.

**Tests:** passes all 22 tests in `test_contains_duplicate.py` for this approach (111 in all; every approach now passes).

Review notes:
- The `if ... return False / return True` pair can be one line: `return len(set(nums)) != len(nums)`. A comparison already gives `True` or `False`, so return it directly.
- Shortest and, for typical inputs, fastest in Python; approach 3 is better when duplicates tend to appear early or when the input is a stream that can't be held all at once.

## Revisits

| # | Due day | Done on | Result | Notes |
|--:|---|---|---|---|
| 1 | 2026-11-28 | 2026-11-28 | Clean | All 4 approaches (brute force, sort and compare neighbours, hash set, set length) re-solved from a blank file; all 222 tests in the folder pass. Two slips in `_validate` were corrected before logging: `TypeError(...)` was written without `raise`, so it was created and thrown away, and a bad element raised `ValueError` where the tests expect `TypeError`. Next revisit: eligible from 2026-12-28 (one calendar month after 2026-11-28); it takes the next free Saturday or Sunday slot in the dashboard queue. |

## Mistakes / edge cases
- Starting the inner loop at `0` (`range(len(nums))`) makes `j` reach `i`, and `nums[i] == nums[i]` is always true: every non-empty list would return `True`. Starting at `i + 1` is what makes it correct.
- `return False` must be **after** both loops. Indented inside the loops, it would return `False` after the very first comparison, so `[1, 2, 1]` would give the wrong answer.
- Compare values with `==`, not `is`. `is` asks "same object", not "equal": `int("1000") is int("1000")` is `False` even though the values are equal, because only small ints (−5 to 256) are shared.
- Empty and one-element lists need no special case: the inner range is empty, so the loops end and `False` is returned.
- Brute force is correct but too slow for 100,000 elements: n(n − 1) / 2 is about 5 billion comparisons.
- (Sorting) `nums.sort()` returns `None` and changes the original; `sorted(nums)` returns a new list. Using `.sort()` breaks "leave `nums` unchanged".
- (Sorting) The neighbour comparison only works **after** sorting; on an unsorted list it misses duplicates that are not adjacent (`[2, 1, 2]`).
- Revisit 1 (`_validate`): an exception is only raised by `raise`; writing `TypeError(...)` on its own builds the object and does nothing else, so bad input slips through. Validation of a wrong *type* (list expected, or an element that is not an int) raises `TypeError`; `ValueError` is for the right type with a wrong value.

## Key takeaway
"Have I seen this value before?" is the question behind this problem. Brute force answers it by re-scanning the rest of the list for every element: n(n − 1) / 2 comparisons, O(n²) time, O(1) space. Correct, and the baseline to beat. The next approaches change how the question is answered: sorting puts equal values side by side (O(n log n)), and a set answers "seen before?" in O(1) (O(n) overall).

Approach 2 adds the next idea: sort first, and duplicates become neighbours, so one comparison per element replaces one per pair. That gives O(n log n) with no extra data structure, but it costs a sorted copy (or a changed input); a hash set (Approach 3) does it in O(n).
