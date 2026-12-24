# Python_Daily

At least one Python DSA problem every weekday (Mon–Fri); weekends are for revisits. For each problem I write a brute-force solution first, then optimize it step by step, with time and space complexity for every approach. A problem solved on a Saturday or Sunday is logged on the Friday before, so the Day numbers count weekdays.

**Started:** Nov 13, 2026

**Roadmap:** [ROADMAP.md](ROADMAP.md) lists the 119 Python DSA problems (Set 1) I'm working through, grouped by pattern, plus 14 testing and A/B-testing problems I do 1–2 a week, with my progress.

## Progress

| Day | Date | Problem | Topic | Pattern | Difficulty | Solutions | Folder |
|----:|------|---------|-------|---------|------------|-----------:|--------|
| 1 | 2026-11-13 | [Two Sum](https://leetcode.com/problems/two-sum/): brute force | Arrays & Hashing | Complement lookup in a dict | Easy | 1 | [06-arrays-and-hashing/two-sum](06-arrays-and-hashing/two-sum/) |
| 1 | 2026-11-13 | [Two Sum](https://leetcode.com/problems/two-sum/): one-pass hash map | Arrays & Hashing | Complement lookup in a dict | Easy | 1 | [06-arrays-and-hashing/two-sum](06-arrays-and-hashing/two-sum/) |
| 2 | 2026-11-16 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/): string reversal, two pointers, reverse half | Math | Digit reversal with % and // | Easy | 3 | [03-math-and-strings/palindrome-number](03-math-and-strings/palindrome-number/) |
| 3 | 2026-11-17 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/): new list, two pointers | Two Pointers | Read/write pointers | Easy | 2 | [07-two-pointers/remove-duplicates-from-sorted-array](07-two-pointers/remove-duplicates-from-sorted-array/) |
| 4 | 2026-11-18 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/): in place, unsorted input | Two Pointers | Read/write pointers | Easy | 1 | [07-two-pointers/remove-duplicates-from-sorted-array](07-two-pointers/remove-duplicates-from-sorted-array/) |
| 4 | 2026-11-18 | [Plus One](https://leetcode.com/problems/plus-one/): string conversion | Math | Carry from the right | Easy | 1 | [03-math-and-strings/plus-one](03-math-and-strings/plus-one/) |
| 5 | 2026-11-19 | [Plus One](https://leetcode.com/problems/plus-one/): map, carry | Math | Carry from the right | Easy | 2 | [03-math-and-strings/plus-one](03-math-and-strings/plus-one/) |
| 5 | 2026-11-19 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/): nested loops, startswith | Strings | Vertical / horizontal scan | Easy | 2 | [03-math-and-strings/longest-common-prefix](03-math-and-strings/longest-common-prefix/) |
| 6 | 2026-11-20 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/): single pass | Math | Value map + look-ahead | Easy | 1 | [03-math-and-strings/roman-to-integer](03-math-and-strings/roman-to-integer/) |
| 6 | 2026-11-20 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/): built-in method, for loop | Strings | Substring search: slide and compare | Easy | 2 | [03-math-and-strings/find-the-index-of-the-first-occurrence-in-a-string](03-math-and-strings/find-the-index-of-the-first-occurrence-in-a-string/) |
| 6 | 2026-11-20 | [Add Binary](https://leetcode.com/problems/add-binary/): built-in conversion | Math | Carry from the right, base 2 | Easy | 1 | [03-math-and-strings/add-binary](03-math-and-strings/add-binary/) |
| 6 | 2026-11-20 | [Add Binary](https://leetcode.com/problems/add-binary/): carry by counting the 1s (no int) | Math | Carry from the right, base 2 | Easy | 4 | [03-math-and-strings/add-binary](03-math-and-strings/add-binary/) |
| 7 | 2026-11-23 | [Add Binary](https://leetcode.com/problems/add-binary/): padded carry | Math | Carry from the right, base 2 | Easy | 1 | [03-math-and-strings/add-binary](03-math-and-strings/add-binary/) |
| 8 | 2026-11-24 | [Add Binary](https://leetcode.com/problems/add-binary/): carry without padding | Math | Carry from the right, base 2 | Easy | 1 | [03-math-and-strings/add-binary](03-math-and-strings/add-binary/) |
| 8 | 2026-11-24 | Parse Log Lines (data Python): split | Strings | re / split parsing into records | Easy | 1 | [03-math-and-strings/parse-log-lines](03-math-and-strings/parse-log-lines/) |
| 9 | 2026-11-25 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/): brute force | Arrays & Hashing | Set membership | Easy | 1 | [06-arrays-and-hashing/contains-duplicate](06-arrays-and-hashing/contains-duplicate/) |
| 10 | 2026-11-26 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/): sort, then compare neighbours | Arrays & Hashing | Set membership | Easy | 1 | [06-arrays-and-hashing/contains-duplicate](06-arrays-and-hashing/contains-duplicate/) |
| 11 | 2026-11-27 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/): string reversal | Math | Digit reversal + overflow check | Medium | 1 | [03-math-and-strings/reverse-integer](03-math-and-strings/reverse-integer/) |
| 11 | 2026-11-27 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/): digit by digit with math, range check at the end | Math | Digit reversal + overflow check | Medium | 1 | [03-math-and-strings/reverse-integer](03-math-and-strings/reverse-integer/) |
| 11 | 2026-11-27 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/): set length comparison | Arrays & Hashing | Set membership | Easy | 1 | [06-arrays-and-hashing/contains-duplicate](06-arrays-and-hashing/contains-duplicate/) |
| 11 | 2026-11-27 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/): digit by digit with math, overflow check before each step | Math | Digit reversal + overflow check | Medium | 1 | [03-math-and-strings/reverse-integer](03-math-and-strings/reverse-integer/) |
| 12 | 2026-11-30 | Descriptive Stats from Scratch (data Python): loops and sorted | Math | Mean, median, mode, std, percentile by hand | Easy | 1 | [03-math-and-strings/descriptive-stats-from-scratch](03-math-and-strings/descriptive-stats-from-scratch/) |
| 13 | 2026-12-01 | Descriptive Stats from Scratch (data Python): the statistics module | Math | Mean, median, mode, std, percentile by hand | Easy | 1 | [03-math-and-strings/descriptive-stats-from-scratch](03-math-and-strings/descriptive-stats-from-scratch/) |
| 14 | 2026-12-02 | Parse Log Lines (data Python): regular expression | Strings | re / split parsing into records | Easy | 1 | [03-math-and-strings/parse-log-lines](03-math-and-strings/parse-log-lines/) |
| 15 | 2026-12-03 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/): hash set, one pass | Arrays & Hashing | Set membership | Easy | 1 | [06-arrays-and-hashing/contains-duplicate](06-arrays-and-hashing/contains-duplicate/) |
| 16 | 2026-12-04 | Word Frequency Counter (data Python): plain dict with an in check | Dictionaries | dict.get / Counter, sort by count then word | Easy | 1 | [04-dictionaries-hash-maps/word-frequency-counter](04-dictionaries-hash-maps/word-frequency-counter/) |
| 17 | 2026-12-07 | Word Frequency Counter (data Python): dict.get with a default | Dictionaries | dict.get / Counter, sort by count then word | Easy | 2 | [04-dictionaries-hash-maps/word-frequency-counter](04-dictionaries-hash-maps/word-frequency-counter/) |
| 18 | 2026-12-08 | Word Frequency Counter (data Python): defaultdict(int) | Dictionaries | dict.get / Counter, sort by count then word | Easy | 3 | [04-dictionaries-hash-maps/word-frequency-counter](04-dictionaries-hash-maps/word-frequency-counter/) |
| 19 | 2026-12-09 | Word Frequency Counter (data Python): Counter | Dictionaries | dict.get / Counter, sort by count then word | Easy | 4 | [04-dictionaries-hash-maps/word-frequency-counter](04-dictionaries-hash-maps/word-frequency-counter/) |
| 20 | 2026-12-10 | [Ransom Note](https://leetcode.com/problems/ransom-note/): dict count and decrement | Dictionaries | Count letters, decrement and compare (Counter) | Easy | 1 | [04-dictionaries-hash-maps/ransom-note](04-dictionaries-hash-maps/ransom-note/) |
| 21 | 2026-12-11 | [Ransom Note](https://leetcode.com/problems/ransom-note/): Counter subtraction | Dictionaries | Count letters, decrement and compare (Counter) | Easy | 2 | [04-dictionaries-hash-maps/ransom-note](04-dictionaries-hash-maps/ransom-note/) |
| 21 | 2026-12-11 | [Ransom Note](https://leetcode.com/problems/ransom-note/): str.count over the set of letters | Dictionaries | Count letters, decrement and compare (Counter) | Easy | 3 | [04-dictionaries-hash-maps/ransom-note](04-dictionaries-hash-maps/ransom-note/) |
| 22 | 2026-12-14 | [Ransom Note](https://leetcode.com/problems/ransom-note/): fixed 26-slot list | Dictionaries | Count letters, decrement and compare (Counter) | Easy | 4 | [04-dictionaries-hash-maps/ransom-note](04-dictionaries-hash-maps/ransom-note/) |
| 23 | 2026-12-15 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/): brute force (count each character) | Dictionaries | Count first, then scan in order | Easy | 1 | [04-dictionaries-hash-maps/first-unique-character-in-a-string](04-dictionaries-hash-maps/first-unique-character-in-a-string/) |
| 24 | 2026-12-16 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/): dict count and second pass | Dictionaries | Count first, then scan in order | Easy | 2 | [04-dictionaries-hash-maps/first-unique-character-in-a-string](04-dictionaries-hash-maps/first-unique-character-in-a-string/) |
| 25 | 2026-12-17 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/): Counter and second pass | Dictionaries | Count first, then scan in order | Easy | 3 | [04-dictionaries-hash-maps/first-unique-character-in-a-string](04-dictionaries-hash-maps/first-unique-character-in-a-string/) |
| 26 | 2026-12-18 | Class Basics: Gradebook (OOP problem): instance attributes only | Object-Oriented Python | Class vs object, __init__, self, instance vs class attributes, @staticmethod, @classmethod, __repr__ / __str__ | Easy | 1 | [01-object-oriented-python/class-basics-gradebook](01-object-oriented-python/class-basics-gradebook/) |
| 27 | 2026-12-21 | Class Basics: Gradebook (OOP problem): class attributes (shared default and counter) | Object-Oriented Python | Class vs object, __init__, self, instance vs class attributes, @staticmethod, @classmethod, __repr__ / __str__ | Easy | 2 | [01-object-oriented-python/class-basics-gradebook](01-object-oriented-python/class-basics-gradebook/) |
| 28 | 2026-12-22 | Bank Account (OOP problem): private balance with @property | Object-Oriented Python | Class, __init__, methods, @property, custom exception | Easy | 1 | [01-object-oriented-python/bank-account](01-object-oriented-python/bank-account/) |

## How the repo is organized

```
Python_Daily/
├── helpers.py                  # loader: finds each problem's solution files + revisit methods
├── pytest.ini                  # tells pytest where helpers.py is
├── .github/workflows/tests.yml # runs pytest on every push
└── 06-arrays-and-hashing/      # one folder per dashboard group (03-math-and-strings,
    │                           # 04-dictionaries-hash-maps, 07-two-pointers, ...), numbered in
    │                           # dashboard order; a group's folder is created when its first
    │                           # problem is started
    └── two-sum/                # one folder per problem, inside its group
        ├── solution_1_<name>.py    # first approach: the Solution class + a short __main__ demo
        ├── solution_2_<name>.py    # each further approach in its own file
        ├── revisits/
        │   └── revisit_N_YYYY-MM-DD.py   # re-solve on its due day: one method per approach
        ├── test_two_sum.py         # tests every solution file and revisit method
        └── notes.md                # problem, approach comparison, mistakes, key takeaway
```

[PYTHON_REFERENCE.md](PYTHON_REFERENCE.md) is a short cheat sheet of the less-common Python used in these solutions.

Re-solves (revisits) go in `<group>/problem-name/revisits/revisit_N_YYYY-MM-DD.py`, named after the day they're due: the first on the Saturday after the week I solved the problem, every later one on the first Sunday on or after one calendar month after the previous revisit. They're written from a blank file, with every approach as its own method (e.g. `twoSum_brute_force`, `twoSum_optimized`). The problem's test file picks them up automatically.

## Running the tests

```bash
pip install -r requirements.txt   # pytest, and numpy for the stats cross-checks
pytest                  # every problem
pytest 06-arrays-and-hashing/two-sum          # one problem
pytest 06-arrays-and-hashing/two-sum -v       # one line per approach and test case
python 06-arrays-and-hashing/two-sum/solution_1_brute_force.py   # run one file on its own: prints its example results
```

Every solved `solution_*.py` ends with an `if __name__ == "__main__":` block that runs the problem's examples (expected output in the comments). It only runs when the file is run directly, never when pytest imports it.

Each `test_*.py` calls `approaches(__file__, "<methodName>")` from `helpers.py`, which imports every `solution_*.py` and every `revisits/revisit_*.py` method in that folder, so one set of test cases checks all of them. A starter that still raises `NotImplementedError` shows as skipped. Problems where you build a CLASS (the OOP group) use `classes(__file__, "<ClassName>")` instead: calling an approach builds an object, `approach.target` is the class and `approach.module` is the solution file (for helpers such as a custom exception). GitHub Actions runs `pytest` on every push (see the Actions tab).

## Topics

- Arrays & Hashing
- Math
- Two Pointers
- Strings
- Object-Oriented Python
