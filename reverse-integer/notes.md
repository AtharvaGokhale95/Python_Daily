# Reverse Integer

**Topic:** Math · **Difficulty:** Medium · [Problem link](https://leetcode.com/problems/reverse-integer/) · LC 7 · Roadmap #7

## Problem
Given a signed 32-bit integer `x`, return `x` with its digits reversed. If reversing `x` makes the value leave the signed 32-bit range `[-2**31, 2**31 - 1]`, return `0`.

Examples: `123` → `321`; `-123` → `-321`; `120` → `21`; `1534236469` → `0` (the reversal, 9646324351, is too big).

Rules in this repo: a non-int `x` raises `TypeError`; an `x` that is not itself a 32-bit number raises `ValueError`.

## What "32-bit range" means
A signed 32-bit integer is stored in 32 bits, one of which is the sign, so it runs from `-2**31 = -2,147,483,648` to `2**31 - 1 = 2,147,483,647`. In C or Java a result past those limits overflows into garbage, so LeetCode asks for `0` instead. Python integers have no size limit and never overflow, so the check has to be written by hand, on the **finished reversed number**.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | String reversal (Day 14) | O(d) | O(d) |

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

## Mistakes / edge cases
- Checking the range on the input instead of on the result: the input always fits, the result may not.
- Returning from inside the sign branch before the range check: negative and positive results both need the check.
- Code after a `return` never runs; a function can only leave through one `return`.
- Trailing zeros: `120` → `"021"` → `int("021")` = `21`. `int()` drops the leading zero.
- Negative numbers in `%` / `//` approaches behave differently in Python (`-123 % 10` is `7`, `-123 // 10` is `-13`); working on `abs(x)` avoids it. The text approach never meets that problem.
- The edge: the largest reversible value is `2147483641` (from `1463847412`); nothing in the valid input range reverses to exactly `2147483647` or `-2147483648`.

## Key takeaway
Build the final answer first (reverse, then re-apply the sign), then check the range once at the end. Python has no overflow, so "return 0 if it overflows" is always an explicit comparison with `-2**31` and `2**31 - 1`. Approaches 2 and 3 (digit by digit with `%` and `//`) do the same without strings; approach 3 is the interview version that checks before each step.
