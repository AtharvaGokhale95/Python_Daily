# Parse Log Lines

**Topic:** Strings · **Difficulty:** Easy · Data Python problem (no LeetCode page) · Roadmap #32 · `DE`

## Problem
Each line of an application log looks like `2026-11-24 10:41:07 ERROR [auth] Invalid token for user=42`, i.e. `<date> <time> <LEVEL> [<service>] <message>`. Write `parseLogs(lines)` that returns one record per valid line, in input order:

```python
{"timestamp": "2026-11-24T10:41:07", "level": "ERROR", "service": "auth", "message": "Invalid token for user=42"}
```

Valid = single spaces between the parts; a real `YYYY-MM-DD HH:MM:SS` moment; LEVEL in DEBUG / INFO / WARNING / ERROR / CRITICAL; a non-empty `[service]` with no spaces; a non-empty message (may contain spaces, brackets, colons). Surrounding whitespace is ignored; blank and malformed lines are skipped. `TypeError` if `lines` isn't a list of strings.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | Split (Day 8) | O(total characters), dominated by `strptime` | O(output) |
| 2 | Regular expression (Day 14) | O(total characters), dominated by `strptime` | O(output) |

### 1. Split
_Idea:_ A helper `_parse_line` handles one line and returns a record or `None`. It strips the line and calls `split(" ", 4)`: at most 4 cuts, so there are at most 5 parts and the message (the 5th) stays whole even though it contains spaces. It then rejects the line on the first failed check: not exactly 5 parts, unknown level, service not wrapped in `[...]` with something inside, date/time not 10/8 characters, or `strptime` raising `ValueError`. `parseLogs` collects the non-`None` results.

**Complexity:** every line is stripped, split and checked once: O(total characters) time; the output list is O(number of valid lines) space. In practice the cost is almost all `datetime.strptime`: ~12–25 µs per call vs ~0.3 µs for the split. 1,000,000 lines took 28.7 s. `datetime.fromisoformat(f"{date}T{time}")` does the same check in ~0.2 µs (≈ 70× faster) once the shape has been checked.

#### Code walkthrough: Approach 1

**Structure and syntax**

| Element | Where | What it does |
|---|---|---|
| `from datetime import datetime` | top | Imports the `datetime` class from the `datetime` module. |
| `LEVELS = {"DEBUG", ...}` | module level | A **set** constant, built once at import; `level in LEVELS` is O(1). |
| `records = []` … `if record is not None: records.append(record)` | `parseLogs` | Keeps only parsed lines. `is not None` (not `if record:`) is the precise check for "not skipped". |
| `@staticmethod def _parse_line(line) -> dict \| None` | helper | One line in, a record or `None` out. Splitting the work into "one line" and "all lines" keeps each piece easy to read and test. |
| `line.strip().split(" ", 4)` | helper | `strip()` drops spaces and `\n`/`\r\n` at both ends; `split(" ", 4)` cuts on single spaces at most 4 times. |
| `if len(parts) != 5: return None` | helper | Too few parts: missing field, missing message, or a blank line (`"".split(" ", 4)` → `['']`). |
| `date, time, level, service_tag, message = parts` | helper | Tuple unpacking; safe only after the length check (otherwise `ValueError: not enough values to unpack`). |
| `level not in LEVELS` | helper | Exact, case-sensitive: `"error"` and `"WARN"` are rejected. |
| `startswith("[") and endswith("]") and len(service_tag) > 2` | helper | Brackets present and at least one character inside. No space check needed: a space inside would have been a split point. |
| `len(date) != 10 or len(time) != 8` | helper | Shape check that `strptime` alone misses: `%m`, `%d`, `%H` accept one digit, so `"2026-1-24"` would otherwise pass. |
| `try: datetime.strptime(...) except ValueError: return None` | helper | Parses the moment; impossible dates/times (Feb 30, 25:00) raise `ValueError`. |
| `moment.isoformat()` | return | `datetime` → `"2026-11-24T10:41:07"`. |
| `service_tag[1:-1]` | return | Slice off the first and last character (the brackets). |

**How each kind of bad line is caught**

| Line (after the date/time) | Caught by |
|---|---|
| `ERROR [auth]` (no message) | 4 parts → `len(parts) != 5` |
| `ERROR [auth]message` | 4 parts |
| double space between fields | empty part shifts everything: level becomes `"10:41:07"` → not in `LEVELS` |
| `error [auth] x`, `WARN [auth] x` | `LEVELS` |
| `ERROR auth x`, `ERROR [] x`, `ERROR [auth x` | bracket / length check |
| `ERROR [my svc] x` | the space splits it: `service_tag = "[my"` → no `]` |
| `2026-1-24 …`, `… 9:41:07 …` | length check (9 / 7 characters) |
| `2026-02-30 …`, `… 25:00:00 …` | `strptime` → `ValueError` |

**Tests:** passes all 37 tests in `test_parse_log_lines.py` (11 valid lines, 19 lines that must be skipped, empty list, mixed list keeps order and leaves the input unchanged, 101,000-line input, 4 bad inputs).

Review notes:
- Brackets inside the service aren't rejected: `[a]b]` → service `"a]b"`, `[[x]]` → `"[x]"`. The spec only says "no spaces", so this passes, but `"[" not in service_tag[1:-1] and "]" not in service_tag[1:-1]` would make it strict.
- Speed: see Complexity; `fromisoformat` after the length checks is the cheap swap if you ever parse millions of lines.

### 2. Regular expression
_Idea:_ Describe the whole line once as a pattern with named groups and let `re.fullmatch` check it. If the line matches, the parts come out of the match by name; if it doesn't, the line is skipped. The pattern covers the shape (digit counts, the five valid levels, the brackets, the single spaces); it cannot know `2026-02-30` is not a real day, so `strptime` still validates the date and time afterwards.

**Complexity:** the regex engine reads each line once: O(total characters) time, O(number of valid lines) space for the output. Timing: about 6.1 µs per line against 6.4 µs for the split version (100,000 lines, best of 3), so the two are equal in practice: `strptime` costs more than either parsing step.

#### Code walkthrough: Approach 2

`parseLogs`, `_validate` and the `TypeError` checks are the same as in Approach 1. New in this approach:

| Element | Where | What it does |
|---|---|---|
| `import re`, `from datetime import datetime` | top | `re` is Python's regular-expression module; `datetime` is the class used to check and format the moment. |
| `LEVELS = {...}` | top | A set of the five valid levels, left over from Approach 1: this approach never uses it (the pattern lists the levels itself). Safe to delete. |
| `-> dict \| None` | `_parse_line` | Type hint: the function returns a dict or `None`. `\|` between types means "or" (Python 3.10+). |
| `line.strip()` | `_parse_line` | Removes leading and trailing whitespace, including `\n` and `\r\n`, before matching. |
| `re.fullmatch(pattern, text)` | `_parse_line` | Returns a match object if the **entire** text fits the pattern, otherwise `None`. (`re.match` only needs the start to fit; `re.search` finds it anywhere. Neither would reject `ERROR [auth] x EXTRA` junk at the end the way `fullmatch` does.) |
| `r"..."` | pattern | A raw string: backslashes stay as written, so `\d` and `\[` reach the regex engine unchanged. |
| Neighbouring strings `r"..." r"..."` | pattern | Python joins adjacent string literals into one; the pattern is split over lines so each part can have its own comment. |
| `(?P<date>...)` | pattern | A **named group**: whatever the inside matches can be fetched later with `match['date']`. The brackets `( )` make the group; `?P<name>` names it. |
| `\d{4}-\d{2}-\d{2}` | pattern | `\d` = one digit; `{4}` = exactly four of them; `-` is a literal dash. So `YYYY-MM-DD`, with exact digit counts. |
| `\d{2}:\d{2}:\d{2}` | pattern | `HH:MM:SS`, two digits each. |
| `DEBUG\|INFO\|WARNING\|ERROR\|CRITICAL` | pattern | `\|` means "or": exactly one of the five words, in uppercase. |
| `\[` and `\]` | pattern | `[` and `]` have a special meaning in regex (a set of characters), so the backslash makes them literal brackets. |
| `\S+` | pattern | `\S` = any character that is **not** whitespace; `+` = one or more. The service is non-empty and has no spaces. |
| `.+` | pattern | `.` = any character; `+` = one or more. The message may contain anything and cannot be empty. |
| A plain space between groups | pattern | One literal space: a double space or missing space makes the match fail. |
| `match['date']` | after the match | A match object can be indexed by group name; same as `match.group('date')`. |
| `if match is None: return None` | `_parse_line` | No match means the shape is wrong, so the line is skipped. |
| `datetime.strptime(text, "%Y-%m-%d %H:%M:%S")` | `_parse_line` | Parses text into a real `datetime`; `ValueError` if it isn't a real moment (`2026-02-30`, `25:00:00`). |
| `try: ... except ValueError: return None` | `_parse_line` | If `strptime` fails, catch the error and skip the line instead of crashing. |
| `moment.isoformat()` | `_parse_line` | The `datetime` back as text: `2026-11-24T10:41:07`. |

**Trace for `"2026-11-24 10:41:07 ERROR [auth] Invalid token for user=42\n"`:** `strip()` drops the newline; `fullmatch` succeeds with date `2026-11-24`, time `10:41:07`, level `ERROR`, service `auth` (the text between `[` and `]`), message `Invalid token for user=42`; `strptime` accepts the date and time; the record is built.

Why the pattern needs exact digit counts: `strptime` alone would accept `2026-1-24` and `9:41:07` (it allows one digit), but the spec says `YYYY-MM-DD` and `HH:MM:SS`, so `\d{2}` rejects them first.

**Tests:** passes all 37 tests in `test_parse_log_lines.py` for this approach (74 with Approach 1).

Review notes:
- `\S+` is greedy and allows `]` and `[` inside the service: `[a]b] x` gives service `a]b`, and `[[x]] y` gives `[x]`. Same as Approach 1, and the spec only says "no spaces". A stricter service would be `[^\[\]\s]+` (anything except brackets and whitespace).
- `LEVELS` is unused here; the comment next to it says it's for valid values, but the pattern lists the levels itself.
- A regex matches a line in one step, but it is no faster than `split` here: see Complexity.

## Revisits

| # | Due day | Done on | Result | Notes |
|--:|---|---|---|---|
| 1 | 2026-11-28 | 2026-11-28 | Needed help | The regex approach passed the first time. The split approach had one bug and `_validate` another; 10 tests failed: the service check was written as `not (starts_with_bracket and ends_with_bracket or len(service_tag) > 2)`, where `and` binds tighter than `or`, so any tag longer than 2 characters passed even without brackets (it must be `... and len(service_tag) > 2`); and the error message used `type(lines).__name` instead of `type(lines).__name__` (inside a class a name starting with two underscores is rewritten to `_Solution__name`, so an `AttributeError` replaced the `TypeError`). After the corrections all 148 tests in the folder pass. Next revisit: eligible from 2026-12-28 (one calendar month after 2026-11-28); it takes the next free Saturday or Sunday slot in the dashboard queue. |

## Mistakes / edge cases
- `strptime` is lenient about digit counts; check the shape (lengths) first.
- Unpack `parts` only after checking `len(parts) == 5`.
- Regex: use `re.fullmatch` for "the whole line must fit" (`re.match` only checks the start) and a raw string `r"..."` for the pattern.
- `split(" ", 4)`, not `split()`: the no-argument form would merge double spaces (hiding a malformed line) and break the message apart.
- Revisit 1 (split approach): when mixing `and` and `or` in one condition, add parentheses; `A and B or C` means `(A and B) or C`. Brackets AND non-empty must both hold, so the last operator is `and`.
- Revisit 1 (`_validate`): the dunder attribute is `__name__` (two trailing underscores); `__name` inside a class is name-mangled and raises `AttributeError`.
- Putting the same quote type inside an f-string, as in `f"{match["date"]}"`, only parses on Python 3.12+; use `match['date']` inside a double-quoted f-string.

## Key takeaway
Parse one line in a helper that returns a record or `None`, reject early on the first failed check, and let a library (`strptime`) validate what's hard to check by hand, after a cheap shape check that covers its blind spots.
