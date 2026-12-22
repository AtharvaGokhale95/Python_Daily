# Add Binary

**Topic:** Math · **Difficulty:** Easy · [Problem link](https://leetcode.com/problems/add-binary/)

## Problem
Given two binary strings `a` and `b`, return their sum as a binary string.

Example: `a = "11"`, `b = "1"` → `"100"`; `a = "1010"`, `b = "1011"` → `"10101"`.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | Built-in conversion (Day 6) | O(n + m) | O(n + m) |
| 2 | Carry from the right, padded with zfill (Day 7) | O(n) | O(n) |
| 3 | Carry without padding, two indices (Day 8) | O(max(n, m)) | O(max(n, m)) |
| 4 | Carry by counting the 1s, no `int()` (Day 6, logged Nov 20) | O(n) | O(n) |

### 1. Built-in conversion
_Idea:_ Let Python do the base conversion both ways: `int(a, 2)` and `int(b, 2)` read the binary strings as ordinary integers, `+` adds them, `bin()` writes the sum back out in binary, and `.removeprefix("0b")` drops the `0b` that `bin()` puts in front.

**Complexity:** n, m = lengths of `a` and `b`. Converting a base-2 string to an int and back is linear (binary is a power-of-2 base, so it's also exempt from Python's 4,300-digit int↔str limit). Adding two big ints is linear too. Total O(n + m) time; the two ints and the result string are O(n + m) space. Timing: a 1,000,000-bit input took 0.06 s.

#### Code walkthrough: Approach 1

**Structure and syntax**

| Element | What it does |
|---|---|
| `self._validate(a, b)` | Rejects bad input first. |
| `int(a, 2)` | Reads `a` as a base-2 number: `int("11", 2)` → `3`. |
| `int(a, 2) + int(b, 2)` | Ordinary integer addition: `3 + 1` → `4`. Python ints have no size limit. |
| `bin(...)` | Integer → binary text **with a prefix**: `bin(4)` → `'0b100'`. The prefix is how a binary literal is written in Python code (`0b100 == 4`), so the text is unambiguous. |
| `.removeprefix("0b")` | Drops the leading `0b`: `'100'`. Returns the string unchanged if it doesn't start with `0b`. |

**Step by step for `a = "1010"`, `b = "1011"`**

| Step | Value |
|---|---|
| `int("1010", 2)` | 10 |
| `int("1011", 2)` | 11 |
| sum | 21 |
| `bin(21)` | `'0b10101'` |
| `.removeprefix("0b")` | `'10101'` |

**`_validate`**

| Element | What it does |
|---|---|
| `for name, value in (("a", a), ("b", b)):` | Runs the same checks on both inputs, with the name for the error message. |
| `isinstance(value, str)` | `TypeError` for anything that isn't a string. |
| `if not value:` | `ValueError` for `""`. |
| `all(ch in "01" for ch in value)` | `ValueError` for any other character. This matters here: `int(x, 2)` on its own would quietly accept `" 1"`, `"1_0"` and `"0b1"`. |

#### Submission history (2026-11-22)
- First try returned `int(a, 2) + int(b, 2)`: the int `4`, not the string `"100"`.
- Second try moved `.removeprefix("0b")` onto the **inputs**, where there is never a prefix (validation only allows 0 and 1), so it still returned an int.
- Final version applies `bin()` and `.removeprefix("0b")` to the **sum**. (The code pasted in chat was the second try; the repo file had the final version, which is what was logged.)

**Tests:** `test_add_binary.py` is Atharva's to write (test plan in the file). Checked meanwhile against Claude's reference tests: 9 cases, 9 bad inputs, 2,000 random sums, all passing.

### 2. Carry from the right, padded with `zfill`
_Idea:_ Do the addition the way you would on paper. First pad the shorter string with leading zeros (`zfill`) so both have the same length `n` and every column has two bits. Then walk the columns from right to left: `total = a[i] + b[i] + carry` (0 to 3), write `total % 2`, carry `total // 2`. After the last column, a leftover carry becomes one extra `1` at the front. Digits are collected right-to-left, so reverse them at the end.

**Complexity:** n = `max(len(a), len(b))`. One pass over n columns, O(n) time. The padded copies and the result list are O(n) space. Timing: 1,000,000 bits in 0.85 s, about 14× slower than Approach 1 (0.06 s): Approach 1's conversion and addition run in C; this loop runs one Python step per bit. Both are instant at LeetCode's limit (10⁴ bits: 0.009 s).

#### Code walkthrough: Approach 2

| Element | Where | What it does |
|---|---|---|
| `carry = 0`, `result = []` | setup | No carry into the rightmost column; digits are collected in a list (appending is O(1); `str +=` would copy). |
| `n = max(len(a), len(b))` | setup | Length of the longer input. |
| `a, b = a.zfill(n), b.zfill(n)` | setup | Tuple assignment: pads both at once. `"1".zfill(3)` → `"001"`. Rebinds the local names only; the caller's strings are untouched (strings are immutable). |
| `for i in reversed(range(n)):` | loop | Indices `n-1, n-2, …, 0`: right to left. |
| `int(a[i])` | loop body | One character → its bit, `"1"` → `1`. |
| `total % 2` | loop body | The bit to write: odd totals (1, 3) → 1, even (0, 2) → 0. |
| `total // 2` | loop body | The carry: 2 or 3 → 1, 0 or 1 → 0. |
| `str(...)` / `result.append(...)` | loop body | Store the bit as a character so `join` can glue them. |
| `if carry: result.append("1")` | after loop | A carry out of the leftmost column adds a new leading bit (`"1" + "1"` → `"10"`). |
| `"".join(reversed(result))` | return | Digits were collected least-significant first; reverse and join into one string. |

**Trace for `a = "1011"`, `b = "11"`** → padded `b = "0011"`

| i | a[i] | b[i] | carry in | total | write | carry out |
|---|---|---|---|---|---|---|
| 3 | 1 | 1 | 0 | 2 | 0 | 1 |
| 2 | 1 | 1 | 1 | 3 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 | 1 | 0 |

`result = ["0", "1", "1", "1"]` → reversed → `"1110"` (11 + 3 = 14 ✓).

Passes Claude's reference tests (9 cases, 9 bad inputs, 2,000 random sums), same as Approach 1.

Review notes:
- Inputs with leading zeros keep them: `"001"` + `"1"` → `"010"`, while Approach 1 returns `"10"`. LeetCode promises no leading zeros, so it doesn't matter there, but `_validate` accepts `"001"`, so the two approaches disagree on input the code allows. Either reject leading zeros in `_validate` or strip them from the result (`.lstrip("0") or "0"`).
- An alternative that skips padding: two indices `i`, `j` and `while i >= 0 or j >= 0 or carry:`, treating a finished string as 0. It also folds the final carry into the loop.

### 3. Carry without padding (two indices)
_Idea:_ Same column-by-column addition as Approach 2, but without `zfill`. Keep one index per string (`i`, `j`), both starting at the last character. Loop while **either** string still has bits **or** a carry is left. Each round, start `total` at `carry`, then add `a[i]` only if `i >= 0` and `b[j]` only if `j >= 0` (a string that has run out counts as 0), moving each index left after using it. Because `carry` is part of the loop condition, the final carry is written inside the loop: no extra `if carry:` after it.

**Complexity:** the loop runs `max(n, m)` times, plus one round for a final carry: O(max(n, m)) time. No padded copies, so the only extra space is the result list, O(max(n, m)). Timing (best of 3, same machine): 1,000,000 bits + 1 bit: 0.72 s vs 0.84 s for Approach 2 (no padding, so most rounds skip one `int()` call); two 1,000,000-bit strings: 1.00 s vs 0.79 s (the two `if` checks per round cost a little more). Same O(n) either way; both are instant at LeetCode's 10⁴ limit (0.008 s).

#### Code walkthrough: Approach 3

| Element | Where | What it does |
|---|---|---|
| `i = len(a) - 1`, `j = len(b) - 1` | setup | Index of the last (rightmost) bit of each string. |
| `while i >= 0 or j >= 0 or carry:` | loop | "Is there any work left?": bits in `a`, bits in `b`, or a carry. `carry` is truthy only when it's 1. |
| `total = carry` | loop body | Start each column with the carry from the column to its right. |
| `if i >= 0: total += int(a[i]); i -= 1` | loop body | Add `a`'s bit only while `a` has bits; then move left. Once `i` is -1, `a` contributes 0. (Without the check, `a[-1]` would quietly read the **last** character again: Python's negative indexing.) |
| `if j >= 0: ...` | loop body | Same for `b`. |
| `result.append(str(total % 2))`, `carry = total // 2` | loop body | Write the bit, keep the carry. |
| `"".join(reversed(result))` | return | Bits were collected right to left. |

**Trace for `a = "11"`, `b = "1"`**

| round | i | j | total (carry + a[i] + b[j]) | write | carry |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 + 1 + 1 = 2 | 0 | 1 |
| 2 | 0 | −1 | 1 + 1 = 2 | 0 | 1 |
| 3 | −1 | −1 | 1 (carry only) | 1 | 0 |

`["0", "0", "1"]` → reversed → `"100"` ✓. Round 3 is the final carry, handled by the `or carry` in the loop condition.

Passes your `test_add_binary.py` (all cases, bad inputs, random sums).

Review notes:
- Like Approach 2, inputs with leading zeros keep them (`"001"` + `"1"` → `"010"`).
- `if carry:` and `while ... or carry` rely on truthiness (0 is falsy); `carry == 1` would say the same thing explicitly.

### 4. Carry by counting the 1s (no `int()`)
_Idea:_ Same column-by-column addition as approach 2, but without turning characters into numbers. In each column, count how many of the three values (bit of `a`, bit of `b`, carry) are `"1"`. The count is always 0, 1, 2 or 3, and it decides everything: an odd count (1 or 3) writes `"1"`, a count of 2 or more carries `"1"`. A leftover carry after the last column becomes a leading `"1"`.

**Complexity:** one pass over n columns with constant work each: O(n) time. The two padded copies and the result list are O(n). Timing: two random 1,000,000-bit strings in 0.15 s, against 0.22 s for the `int()` version of approach 2 (no `int()` call per character).

#### Code walkthrough: Approach 4

| Element | What it does |
|---|---|
| `a.zfill(width)` | Pads `a` on the left with `"0"` up to `width` characters and returns a new string: `"11".zfill(4)` is `"0011"`. |
| `reversed(range(width))` | Goes through the indices `width - 1 … 0`, so columns are added right to left. |
| `a_padded[idx] == "1"` | Compares the character with the string `"1"`; the answer is `True` or `False`. |
| `(x == "1") + (y == "1") + (carry == "1")` | `True` and `False` are the integers 1 and 0 (`bool` is a subclass of `int`), so adding them counts how many are `"1"`. No `int()` call is needed. |
| `"1" if ones % 2 else "0"` | A conditional expression. `ones % 2` is the remainder after dividing by 2: 1 (true) for a count of 1 or 3, 0 (false) for 0 or 2. |
| `"1" if ones >= 2 else "0"` | The carry is `"1"` when at least two of the three values are 1. |
| `result.append(write)` | Collects the digits right to left; `reversed(result)` puts them back in reading order. |
| `if carry == "1": result.append("1")` | A carry still left after the last column is a new leading digit (`"1" + "1"` → `"10"`). It must be compared to the string `"1"`, not the number 1. |
| `"".join(reversed(result))` | Glues the digits into one string. |

**Trace for `a = "11"`, `b = "1"`:** `width = 2`, `a_padded = "11"`, `b_padded = "01"`. Column 1: 1 + 1 + carry 0 → count 2 → write `"0"`, carry `"1"`. Column 0: 1 + 0 + carry 1 → count 2 → write `"0"`, carry `"1"`. The loop ends with carry `"1"`, so append `"1"`: `result = ["0", "0", "1"]`, reversed `"100"`.

**Tests:** passes all 19 reference tests (the LeetCode examples, different lengths, carry out of the top column, a carry at every step, 10,000 bits, bad inputs, random sums against `bin(int(a, 2) + int(b, 2))`). Took 3 tries: the first version indexed the unpadded strings (`IndexError`), then compared `carry == 1` (the string `"1"` never equals the number 1), so the leading digit was lost, and a stray `else 0` made `carry` a number in one branch.

Review notes:
- Correct and clearly explained; replacing the four `if ones == ...` blocks with two conditional expressions is the right simplification.
- `carry` must always be a string, or the `carry == "1"` comparisons silently stop matching.
- The `"""Approach 2..."""` line under `self._validate(...)` was a stray string, not a docstring; it was removed when logging.

## Revisits

| # | Due day | Done on | Result | Notes |
|--:|---|---|---|---|
| 1 | 2026-11-21 | 2026-11-21 | Needed help | Approaches 1, 2 and 4 passed the first time. Approach 3 (no padding) failed 10 tests: the loop used `and` instead of `or` (it never started), `b[i]` used the wrong index, a missing digit was not treated as 0, and `i` and `j` were never decreased. After the correction all 76 tests passed. Next revisit: eligible from 2026-12-21 (one calendar month after 2026-11-21); it takes the next free Saturday or Sunday slot in the dashboard queue. |

## Mistakes / edge cases
- Returning the int instead of converting back to a binary string: the return type in the signature (`-> str`) is the reminder.
- The `0b` prefix appears on `bin()`'s **output**, never on the inputs.
- `int(x, 2)` is lenient (spaces, `_`, `0b`), so input validation has to be explicit.
- `bin(n)[2:]` also works for non-negative sums; `format(n, "b")` avoids the prefix entirely.
- Revisit 1, approach 3: with two indices, the loop must run `while i >= 0 or j >= 0 or carry` (any digit left, or a carry), each digit needs its own guard (`int(a[i]) if i >= 0 else 0`), and both indices must move (`i -= 1`, `j -= 1`). Using `and` stops at the shorter string.

## Key takeaway
Convert in, compute, convert out: `int(text, 2)` → arithmetic → `bin()` / `format(n, "b")`. When asked to do it without converting (the usual follow-up), add column by column from the right: write `total % 2`, carry `total // 2`, don't forget the final carry, reverse at the end. Same template as Plus One, in base 2.
