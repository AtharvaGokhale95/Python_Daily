# Word Frequency Counter

**Topic:** Dictionaries · **Difficulty:** Easy · Data Python problem (no LeetCode page) · Roadmap #11

## Problem
Given a string `text`, count how often each word appears and return a list of `(word, count)` tuples, most frequent first; words with the same count are in alphabetical order.

Example: `"the cat and the hat. The END!"` → `[("the", 3), ("and", 1), ("cat", 1), ("end", 1), ("hat", 1)]`.

Rules: counting is case-insensitive; a word is a run of letters a-z, digits 0-9 and apostrophes (anything else separates words); apostrophes at either end are removed and a word that ends up empty is dropped; no words → `[]`; a non-string `text` raises `TypeError`.

## Approaches

| # | Approach | Time | Space |
|---|----------|------|-------|
| 1 | Plain dict with an `in` check (Day 16) | O(n + k log k) | O(n + k) |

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

## Mistakes / edge cases
- `counts[w] += 1` on a key that doesn't exist yet raises `KeyError`: the `in` check (or `.get`, `defaultdict`, `Counter` in the other approaches) is what prevents it.
- Ties: `Counter.most_common()` orders equal counts by first appearance, not alphabetically, so the explicit `(-count, word)` sort key is needed.
- Strip apostrophes from the ends after `findall`, and drop words that become empty.

## Key takeaway
Counting with a dict is "look up, then add or create"; sorting by several things at once is a key that returns a tuple, with a minus sign to flip a number into descending order.
