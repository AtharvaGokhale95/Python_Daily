# Word Frequency Counter

**Topic:** Dictionaries · **Difficulty:** Easy · Data Python problem (no LeetCode page) · Roadmap #34

## Problem
Given a string `text`, count how often each word appears and return a list of `(word, count)` tuples, most frequent first; words with the same count are in alphabetical order.

Example: `"the cat and the hat. The END!"` → `[("the", 3), ("and", 1), ("cat", 1), ("end", 1), ("hat", 1)]`.

Rules: counting is case-insensitive; a word is a run of letters a-z, digits 0-9 and apostrophes (anything else separates words); apostrophes at either end are removed and a word that ends up empty is dropped; no words → `[]`; a non-string `text` raises `TypeError`.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | Plain dict with an `in` check (Day 16) | O(n + k log k) | O(n + k) |
| 2 | `dict.get` with a default (Day 17) | O(n + k log k) | O(n + k) |
| 3 | `defaultdict(int)` (Day 18) | O(n + k log k) | O(n + k) |
| 4 | `Counter` (Day 19) | O(n + k log k) | O(n + k) |

n = total words, k = distinct words.

### 1. Plain dict with an `in` check
_Idea:_ Pull the raw words out with a regex, strip apostrophes from both ends, and count them in an ordinary dict: if the word is already a key add 1, otherwise create it with 1. Then sort the `(word, count)` pairs by count descending and word ascending.

**Complexity:** the regex and the loop each read every word once, and each `in` / `+=` on a dict is O(1) on average: O(n). Sorting the k distinct words is O(k log k). Space: the list of raw words O(n) plus the dict O(k). Timing: 1,000,000 words (10,000 distinct) in 0.19 s.

#### Code walkthrough: Approach 1

| Element | What it does |
|---|---|
| `import re` | Python's regular-expression module. |
| `text.lower()` | A lower-case copy of the text, so "The" and "the" count as one word. |
| `re.findall(r"[a-z0-9']+", ...)` | Returns a **list of every match**, left to right. `[a-z0-9']` is a character class: one letter, digit or apostrophe; `+` means one or more, so each match is a whole run. Everything outside the class (spaces, `.`, `,`, `!`, newlines) is skipped, which is how it splits the words. |
| `counts = {}` | An empty dict: word → count. |
| `word.strip("'")` | `str.strip(chars)` removes those characters from **both ends only**: `"'hello'"` → `"hello"`, `"don't"` stays `"don't"`, `"''"` → `""`. |
| `if not final_word: continue` | An empty string is falsy; `continue` skips straight to the next loop round, so it isn't counted. |
| `if final_word in counts:` / `counts[final_word] += 1` | Key already there: add 1. `in` on a dict checks the keys in O(1) on average. |
| `else: counts[final_word] = 1` | First time this word is seen: create the key. (Writing `counts[w] += 1` for a missing key would raise `KeyError`.) |
| `counts.items()` | The `(key, value)` pairs, here `(word, count)`. |
| `sorted(..., key=lambda item: (-item[1], item[0]))` | `sorted` returns a **new** list. `key` is called once per pair and returns what to sort by: the tuple `(-count, word)`. Tuples compare left to right, so the negated count puts the highest counts first, and only equal counts fall through to the word, which sorts alphabetically. The list holds the original `(word, count)` tuples, not the keys. |
| `lambda item: ...` | A small unnamed function in one expression: same as `def key(item): return (-item[1], item[0])`. |
| `sorted({}.items())` | An empty dict gives `[]`, which covers the "no words" rule without an extra `if`. |

**Trace for `"the cat and the hat. The END!"`:** lower-case → `"the cat and the hat. the end!"`; `findall` → `['the', 'cat', 'and', 'the', 'hat', 'the', 'end']`; counts → `{'the': 3, 'cat': 1, 'and': 1, 'hat': 1, 'end': 1}`; sort keys `(-3, 'the')`, `(-1, 'and')`, `(-1, 'cat')`, `(-1, 'end')`, `(-1, 'hat')` → the expected list.

**Tests:** passes all 23 of Claude's reference tests (example, single and repeated words, empty and punctuation-only text, count order, alphabetical ties including one that `Counter.most_common()` would get wrong, case, punctuation and newlines, apostrophes, digits, a non-ASCII letter, list-of-tuples type, 4 bad inputs, a 100,001-word text). `test_word_frequency_counter.py` is Atharva's to write.

Review notes:
- Clean and well commented; the long comment on the sort key is a good explanation to keep.
- A non-ASCII letter splits a word (`"café"` → `"caf"`), because the class only lists a-z. That follows the rule as written; `[^\W_]` or `\w` would keep accented letters.

### 2. `dict.get` with a default
_Idea:_ Same regex split and apostrophe strip as approach 1, but the counting is one line: `counts[word] = counts.get(word, 0) + 1`. `.get(word, 0)` returns the current count, or `0` if the word hasn't been seen, so there is no `in` check and no `if/else`. Then the same sort.

**Complexity:** identical to approach 1: O(n) to count (`.get` and the assignment are O(1) on average) plus O(k log k) to sort; space O(n + k). Timing: 1,000,000 words in 0.26 s.

#### Code walkthrough: Approach 2

| Element | What it does |
|---|---|
| `counts.get(final_word, 0)` | `dict.get(key, default)` returns the value for `key`, or `default` when the key is missing; unlike `counts[key]` it never raises `KeyError`. |
| `counts[final_word] = ... + 1` | Evaluates the right side first (current count + 1), then stores it, creating the key if needed. This replaces approach 1's `if ... in counts / += 1 / else = 1`. |
| `self._validate(text)` | Calls the helper that raises `TypeError` for a non-str; `self.` is how a method calls another method of the same object. |
| `@staticmethod` | A method that doesn't need `self`, so it can be called as `self._validate(text)` without using the instance. |
| `isinstance(text, str)` | True if `text` is a `str`. `not` flips it, so the `raise` runs for anything else. |
| `raise TypeError(f"... {type(text).__name__}")` | Stops the function with a `TypeError`; the f-string shows the type's name (e.g. `int`) in the message. |
| `if __name__ == "__main__":` | Runs the demo prints only when the file is run directly with `python file.py`, not when tests import it. |

The regex, `strip("'")`, `continue` and `sorted(..., key=lambda ...)` lines are the same as approach 1 (see its walkthrough).

**Tests:** passes all 23 of Claude's reference tests on the first try.

Review notes:
- Clear comments, including the explanation of the sort key.
- Same non-ASCII behaviour as approach 1 (`"café"` → `"caf"`), which follows the a-z rule.

### 3. `defaultdict(int)`
_Idea:_ Same regex split and apostrophe strip, but the dict fills in missing keys itself. `defaultdict(int)` calls `int()` (which returns `0`) the first time a missing key is read, stores it, and returns it, so `counts[word] += 1` works on the very first sighting. Then the same sort.

**Complexity:** identical to approaches 1 and 2: O(n) to count plus O(k log k) to sort; space O(n + k). Timing: 1,000,000 words in 0.23 s.

#### Code walkthrough: Approach 3

| Element | What it does |
|---|---|
| `from collections import defaultdict` | Imports `defaultdict` from the standard-library `collections` module. |
| `defaultdict(int)` | A dict subclass that takes a **factory function** (here `int`). When you read a key that isn't there, it calls the factory with no arguments, stores the result under that key, and returns it. `int()` is `0`, so every new word starts at 0. |
| `counts[final_word] += 1` | Read (creating `0` if missing), add 1, write back. With a plain dict this raises `KeyError` for an unseen word. |
| `counts.items()` | `(word, count)` pairs, exactly as for a normal dict; `sorted(...)` returns a plain list of tuples. |

The regex, `strip("'")`, `continue`, the `sorted` key lambda, `_validate` and the `__main__` block work as in approaches 1 and 2.

**Tests:** passes all 23 of Claude's reference tests on the first try.

Review notes:
- Good comments; the commented-out `if/else` shows what the `defaultdict` replaces.
- Gotcha: *reading* a missing key (`counts["x"]`, even just in a test or a print) **creates** it with 0; use `"x" in counts` or `counts.get("x")` to check without adding.

### 4. `Counter`
_Idea:_ Same regex split, but the apostrophe strip and the empty-word filter happen in one list comprehension, and `Counter(words)` then does all the counting in a single call. The same `(-count, word)` sort gives the final order.

**Complexity:** O(n) for the regex, the comprehension and `Counter` (it counts in C), plus O(k log k) to sort; space O(n + k). Timing: 1,000,000 words in 0.22 s, the fastest of the four (the gap is small).

#### Code walkthrough: Approach 4

| Element | What it does |
|---|---|
| `from collections import Counter` | Imports `Counter`, a dict subclass for counting. |
| `[word.strip("'") for word in raw_words if word.strip("'")]` | A **list comprehension**: `[expression for item in iterable if condition]` builds a new list in one line. For each `word` it computes `word.strip("'")`; the trailing `if` keeps the item only when the stripped word is non-empty (an empty string is falsy). Same result as the loop with `continue`, but `strip` runs twice per word. |
| `Counter(words)` | Counts every item of an iterable and returns a dict-like `{word: count}`; a word that appears is created with its count, so no `KeyError` handling is needed. |
| `Counter({'the': 3, ...})` | What printing a Counter looks like; it's still a dict, so `.items()` works. |
| `counts.items()` + `sorted(..., key=lambda item: (-item[1], item[0]))` | Same sort as approaches 1 to 3: highest count first, ties A to Z. |
| `Counter.most_common()` | Returns `(word, count)` pairs by count, but ties keep **first-appearance order**, not alphabetical. That's why the explicit sort key is used instead. |

**Tests:** passes all 23 of Claude's reference tests on the first try.

Review notes:
- Clean and short. The comment explaining the list-comprehension syntax is a good one to keep.
- `word.strip("'")` runs twice per word (once for the value, once in the `if`). It's harmless here; a generator inside `Counter(...)` or the walrus operator `(w := word.strip("'"))` would strip once.

## Revisits

| # | Due day | Done on | Result | Notes |
|--:|---|---|---|---|
| 1 | 2026-12-05 | 2026-12-05 | Needed help | All 4 approaches (plain dict with an `in` check, `dict.get`, `defaultdict(int)`, `Counter`) were re-solved from a blank file and pass all 184 tests in the folder (92 for the revisit). Next revisit: eligible from 2027-01-05 (one calendar month after 2026-12-05); it takes the next free Saturday or Sunday slot in the dashboard queue. |

## Mistakes / edge cases
- `counts[w] += 1` on a key that doesn't exist yet raises `KeyError`: the `in` check (or `.get`, `defaultdict`, `Counter` in the other approaches) is what prevents it.
- Ties: `Counter.most_common()` orders equal counts by first appearance, not alphabetically, so the explicit `(-count, word)` sort key is needed.
- Strip apostrophes from the ends after `findall`, and drop words that become empty.
- Revisit 1: the apostrophe strip has to happen per word, after `re.findall`, and the empty result must be dropped (`if not final_word: continue`): `"' ''"` yields only empty words. The check is on emptiness, not `None`.
- Revisit 1: `self._validate(text)` placed above the `"""Approach N"""` string means the string is no longer a docstring; put the docstring first, then the validate call.
- Revisit 1: all four approaches share the same split-and-strip step and differ only in how they count; sorting with `key=lambda item: (-item[1], item[0])` is what gives count descending, then word ascending.

## Key takeaway
All four approaches differ only in how they count (`in`/`else`, `.get`, `defaultdict`, `Counter`); the split and the sort are the same. Counting with a dict is "look up, then add or create"; sorting by several things at once is a key that returns a tuple, with a minus sign to flip a number into descending order.
