# Reverse Integer

**Topic:** Math · **Difficulty:** Medium · [Problem link](https://leetcode.com/problems/reverse-integer/) · LC 7 · Roadmap #30

## Problem
Given a signed 32-bit integer `x`, return `x` with its digits reversed. If reversing `x` makes the value leave the signed 32-bit range `[-2**31, 2**31 - 1]`, return `0`.

Examples: `123` → `321`; `-123` → `-321`; `120` → `21`; `1534236469` → `0` (the reversal, 9646324351, is too big).

Rules in this repo: a non-int `x` raises `TypeError`; an `x` that is not itself a 32-bit number raises `ValueError`.

## What "32-bit range" means
A signed 32-bit integer is stored in 32 bits, one of which is the sign, so it runs from `-2**31 = -2,147,483,648` to `2**31 - 1 = 2,147,483,647`. In C or Java a result past those limits overflows into garbage, so LeetCode asks for `0` instead. Python integers have no size limit and never overflow, so the check has to be written by hand, on the **finished reversed number**.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | String reversal (Day 11) | O(d) | O(d) |
| 2 | Digit by digit with math, range check at the end (Day 11) | O(d) | O(1) |
| 3 | Digit by digit with math, overflow check before each step (Day 11) | O(d) | O(1) |

d = number of digits (at most 10 for a 32-bit number, so in practice constant).

### 1. String reversal
_Idea:_ Treat the number as text. `str(abs(x))` is the digits without a sign, `[::-1]` reverses them, and `int()` turns the reversed text back into a number (a leading zero from a trailing zero such as `"021"` disappears: `21`). Put the sign back, then test the 32-bit range once on that final number and return `0` if it doesn't fit.

**Complexity:** converting to text, reversing and converting back each touch every digit once: O(d) time and O(d) extra space for the strings. With d ≤ 10 it is effectively O(1). Timing: about 0.3 µs per call (1,000,000 calls took 0.28 s).

#### Code walkthrough: Approach 1

**Structure and syntax**

| Element | Where | What it does |
|---|---|---|
| `def reverse(self, x: int) -> int:` | method | LeetCode's method name. `x: int` and `-> int` are type hints: documentation only, Python does not enforce them. |
| `"""Return x with ..."""` | first statement | A docstring: the first statement of the method, so Python stores it as documentation. |
| `self._validate(x)` | first line | Rejects bad input before any work (see below). |
| `abs(x)` | line 1 | The absolute value, i.e. without the sign: `abs(-123)` → `123`. |
| `str(...)` | line 1 | Number → text: `123` → `"123"`. Needed because an int cannot be sliced. |
| `[::-1]` | line 1 | Slice `[start:stop:step]` with no start or stop and a step of -1: the text read backwards, `"123"` → `"321"`. It returns a new string. |
| `int(...)` | line 1 | Text → number. `int("021")` is `21`: leading zeros are dropped. |
| `result = -x_rev if x < 0 else x_rev` | line 2 | A conditional expression `A if condition else B`: the negative of `x_rev` when `x` is negative, otherwise `x_rev` itself. |
| `-2**31 <= result <= 2**31 - 1` | range check | A chained comparison: it means `-2**31 <= result and result <= 2**31 - 1`, true only when `result` is inside the range. |
| `2**31` | range check | `**` is "to the power of": 2 × 2 × ... 31 times = 2,147,483,648. `**` binds tighter than a minus sign in front, so `-2**31` is `-(2**31)`, not `(-2)**31` (compare `-2**2` = -4 and `(-2)**2` = 4). |
| `return result` / `return 0` | end | Return the number if it fits; otherwise fall through to `return 0`. A `return` leaves the method immediately, so the second one is only reached when the `if` was false. |

**Trace for `x = -123`**

| Step | Value |
|---|---|
| `abs(x)` | `123` |
| `str(...)` | `"123"` |
| `[::-1]` | `"321"` |
| `int(...)` → `x_rev` | `321` |
| `x < 0` → `result` | `-321` |
| range check | `-2147483648 <= -321 <= 2147483647` is true → return `-321` |

**Trace for `x = 1534236469` (overflow)**

| Step | Value |
|---|---|
| reversed text → `x_rev` | `"9646324351"` → `9646324351` |
| `result` | `9646324351` (x is positive) |
| range check | `9646324351 <= 2147483647` is false → `return 0` |

**`_validate`**

| Element | What it does |
|---|---|
| `@staticmethod` | The method uses only its argument, so it needs no `self`. Called as `self._validate(x)`. The leading `_` marks it as an internal helper. |
| `isinstance(x, int)` | `True` if `x` is an int (or a subclass). A string, float or `None` fails → `TypeError`. (`True` and `False` are ints in Python, so they pass.) |
| `f"x must be an int, got {type(x).__name__}"` | An f-string: `{...}` is replaced by the value of the expression inside; `type(x).__name__` is the type's name as text, e.g. `str`. |
| `not -2**31 <= x <= 2**31 - 1` | The same chained comparison on the **input**: an `x` outside the 32-bit range is not a valid input → `ValueError`. |
| `raise TypeError(...)` / `raise ValueError(...)` | Stops the method and signals the error to the caller; `TypeError` = wrong kind of value, `ValueError` = right kind, unacceptable value. |

**Test cases** (Claude's reference tests, kept outside the repo; `test_reverse_integer.py` is Atharva's to write)

| Input `x` | Expected | What it checks |
|---|---|---|
| `123`, `-123` | `321`, `-321` | The sign is kept |
| `120`, `1200`, `100000`, `-10` | `21`, `21`, `1`, `-1` | Trailing zeros disappear |
| `0`, `7`, `-7`, `1221` | same | Zero, one digit, palindrome |
| `2147483412` | `2143847412` | Large, still fits |
| `1463847412`, `-1463847412` | `2147483641`, `-2147483641` | Right at the edge, still fits |
| `1534236469` | `0` | LeetCode's overflow example |
| `2147483647`, `-2147483648` | `0` | The 32-bit limits themselves |
| `1563847412`, `-1563847412` | `0` | Just past the edge, both signs |
| `"123"`, `12.5`, `None` | `TypeError` | Not an int |
| `2**31`, `-2**31 - 1` | `ValueError` | Input is not a 32-bit number |
| 10,000 random 32-bit numbers | matches the string version | Random inputs |

All 24 tests pass. Also checked against a digit-by-digit `%` / `//` reference on 200,000 random numbers with no mismatches.

#### Submission history (2026-11-27)
- First try had no range check, so `1534236469` returned `9646324351` (6 of 24 tests failed).
- Second try tested the **input** `x` instead of the reversed number, and its `else: return 0` caught every positive `x`, so `123` returned `0`; the lines after that `return` could never run.
- Final version builds the signed result first and checks that one number once.

Review notes:
- The check must be on the reversed number, not on `x`: `_validate` has already guaranteed that `x` fits.
- `x_rev` is a number, not text, once `int(...)` has run; the name is a little misleading (`reversed_digits` or `magnitude` reads better).
- `True` passes `_validate` because `bool` is a subclass of `int` (`reverse(True)` returns `1`). Harmless here.

### 2. Digit by digit with math, range check at the end
_Idea:_ Do what the string version does without any strings. The last digit of a number is `n % 10` and `n // 10` removes it, so a loop can peel digits off the right end of `abs(x)` while the reversed number grows on the right: `rev = rev * 10 + digit` shifts what is already in `rev` one place left and adds the new digit. Put the sign back at the end and check the 32-bit range once on that finished number.

**Complexity:** one loop round per digit: O(d) time. Only a few integer variables (`rev`, `n`, `result`): O(1) extra space. Timing (best of 3): a 10-digit input took 0.63 µs against 0.25 µs for Approach 1, because the loop runs in Python while `str()`, `[::-1]` and `int()` run in C; for 3 digits they are equal (0.25 µs).

#### Code walkthrough: Approach 2

`_validate` and the docstring are the same as in Approach 1. New in this approach:

| Element | Where | What it does |
|---|---|---|
| `rev = 0` | setup | The reversed number being built, starting empty. |
| `n = abs(x)` | setup | The working copy, without sign, that the loop eats away. `x` itself is kept because its sign is needed at the end. Working on a positive number avoids Python's rounding-down behaviour for negatives (`-123 // 10` is `-13`, `-123 % 10` is `7`). |
| `while n > 0:` | loop | Repeats while there are digits left. A `for` loop does not fit because there is nothing to iterate over: a number of unknown length is eaten from the right. `while n:` means the same (0 is falsy). |
| `n % 10` | loop body | Remainder after dividing by 10 = the last digit: `123 % 10` → `3`. |
| `rev * 10 + n % 10` | loop body | `rev * 10` makes room on the right by shifting every digit one place left (`32 * 10` → `320`); `+ digit` fills the new place. `%` runs before `+`. |
| `n = n // 10` | loop body | Integer division: drops the last digit, `123 // 10` → `12`. When `n` becomes `0` the loop stops. |
| `result = -rev if x < 0 else rev` | after loop | Conditional expression: re-apply the sign. |
| `return result if -2**31 <= result <= 2**31 - 1 else 0` | end | The conditional expression in the `return` line: the chained comparison is the condition (same range check as Approach 1), `result` when it fits, `0` when it doesn't. |
| `x = 0` | edge case | `n = 0`, so the loop never runs and `rev` stays `0`. |

**Trace for `x = 120`**

| Round | `n` before | `n % 10` | `rev` after | `n // 10` |
|---|---|---|---|---|
| 1 | 120 | 0 | 0 * 10 + 0 = 0 | 12 |
| 2 | 12 | 2 | 0 * 10 + 2 = 2 | 1 |
| 3 | 1 | 1 | 2 * 10 + 1 = 21 | 0 |

The loop ends with `n = 0`, `result = 21`, which fits the range → `21`. The trailing zero disappeared by itself: `rev * 10 + 0` with `rev` still `0` stays `0`.

Passes the same reference tests as Approach 1 (24 tests per approach, 48 together). 300,000 random numbers give the same answer as Approach 1, and the 32-bit limits, `0` and `1000000003` were checked by hand.

Review notes:
- The comments in the file explain the idea well; one small typo (`this condition end only when...`) and a few stray blank lines.
- `n = n // 10` can be written `n //= 10`.
- Python can compute `rev` past the limit without trouble, which is why checking once at the end works here. In C or Java the multiplication itself would overflow; Approach 3 does the check before each step instead.

### 3. Digit by digit with math, overflow check before each step
_Idea:_ The same loop as Approach 2, but the range is guarded **before** each step instead of once at the end. This is how it has to be done in C or Java, where `rev * 10 + digit` would overflow and wrap around before you could look at it. Here only the positive limit is tested, `INT_MAX = 2**31 - 1 = 2147483647`: `rev * 10 + digit` is past it exactly when `rev > INT_MAX // 10` (`214748364`), or when `rev == INT_MAX // 10` and `digit > 7` (the last digit of `2147483647`). Otherwise the step is safe.

**Complexity:** one loop round per digit: O(d) time, a few integer variables: O(1) space.

#### Code walkthrough: Approach 3

| Element | Where | What it does |
|---|---|---|
| `INT_MAX = 2**31 - 1` | setup | Named constant for the upper limit, so the check reads like the rule. |
| `digit = n % 10` | loop body | Saves the last digit before `n` changes (`%` = remainder after dividing by 10). |
| `n = n // 10` | loop body | Integer division drops the last digit. |
| `INT_MAX // 10` | check | `2147483647 // 10` → `214748364`: the biggest `rev` that can still take another digit. |
| `rev > INT_MAX // 10 or (...)` | check | `or` is true if either side is. Bigger than `214748364`: any digit overflows. |
| `rev == INT_MAX // 10 and digit > 7` | check | `and` needs both. At exactly `214748364` only digits `0`–`7` fit, since the limit ends in `7`. `==` compares; a single `=` would assign. |
| `return 0` inside the loop | check | Leaves the function at once. Nothing is built past the limit. |
| `return -rev if x < 0 else rev` | after loop | Conditional expression: re-apply the sign. |

Only the positive limit is tested, even for negative `x`, because the loop works on `abs(x)`. That is safe here: a valid input has at most 10 digits and starts with 1 or 2 (at most `2147483648`), so its reversal never ends in 8 or 9 at the critical step.

Passes the same reference tests (24 per approach) and the repo test file (63 tests in all).

Review notes:
- First version compared `rev == INT_MAX` instead of `rev == INT_MAX // 10`. With `_validate` bypassed, `reverse(8463847412)` returned `2147483648`. The tests couldn't catch it because valid inputs never reach that branch; found by reading the code. Fixed before logging.
- Comment wording: `2**31` is a count of values, not bits, and the `# 2**32 =` line is unfinished.

## Revisits

| # | Due day | Done on | Result | Notes |
|--:|---|---|---|---|
| 1 | 2026-11-28 | 2026-11-28 | Needed help | All 3 approaches (string reversal, math with the range check at the end, math with the overflow check before each step) passed all 63 revisit tests on the first run; Atharva rated it "needed help". Approach 3 correctly uses `rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7)` and a negative input cannot produce a magnitude of 2**31 because its reverse would not fit the input range. Next revisit: eligible from 2026-12-28 (one calendar month after 2026-11-28); it takes the next free Saturday or Sunday slot in the dashboard queue. |

## Mistakes / edge cases
- Checking the range on the input instead of on the result: the input always fits, the result may not.
- Returning from inside the sign branch before the range check: negative and positive results both need the check.
- Code after a `return` never runs; a function can only leave through one `return`.
- Trailing zeros: `120` → `"021"` → `int("021")` = `21`. `int()` drops the leading zero.
- Negative numbers in `%` / `//` approaches behave differently in Python (`-123 % 10` is `7`, `-123 // 10` is `-13`); working on `abs(x)` avoids it. The text approach never meets that problem.
- The edge: the largest reversible value is `2147483641` (from `1463847412`); nothing in the valid input range reverses to exactly `2147483647` or `-2147483648`.
- Revisit 1 (needed help): the pieces that needed a second look were the overflow test before each step (`INT_MAX // 10` and the last digit 7) and `abs(x)` with the sign put back at the end.

## Key takeaway
Build the final answer first (reverse, then re-apply the sign), then check the range once at the end. Python has no overflow, so "return 0 if it overflows" is always an explicit comparison with `-2**31` and `2**31 - 1`. Approach 2 does the same without strings (`% 10` takes the last digit, `// 10` drops it, `rev * 10 + digit` appends it); Approach 3 is the interview version that checks before each step so the value never grows past the limit.
