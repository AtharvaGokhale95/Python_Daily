# Roadmap — Set 1

119 Python DSA problems, grouped by pattern, plus 14 testing and A/B-testing problems (groups 18–19, done 1–2 a week alongside the DSA groups), to finish before applying for Data Scientist and Data Engineer roles. I solve them top to bottom, one group at a time: the easy problems teach the pattern's template, the mediums teach its variations. Most are LeetCode problems; the rest are data-Python problems (group-by, dedupe, sessionizing …), object-oriented Python exercises (classes, inheritance, exceptions, special methods) and data structures built from scratch. Machine learning is practised separately, not here.

**Progress:** 16 / 133 solved · 1 in progress · 0 mastered

**Mastery rule:** every solved problem is re-solved from a blank file, without notes, on weekends: the first revisit on the Saturday after the week I solved it, every later one on the first Sunday on or after one calendar month after the previous revisit (done clean or with help). Three clean re-solves in a row = mastered. A late revisit is logged for the day it was due, so the schedule doesn't move.

Status: ✅ solved (every planned approach done) · 🚧 in progress (some approaches still open) · ⭐ mastered · 🔜 up next · ⬜ not started. `DS` / `DE` = mainly asked for that role. *(optional)* = lower priority for DS / DE interviews.

| # | Pattern group | Solved |
|--:|---|--:|
| 1 | [Object-Oriented Python](#1-object-oriented-python) | 1/17 |
| 2 | [Data Structures from Scratch](#2-data-structures-from-scratch) | 0/6 |
| 3 | [Math & Strings](#3-math--strings) | 9/10 |
| 4 | [Dictionaries (Hash Maps)](#4-dictionaries-hash-maps) | 3/11 |
| 5 | [NumPy (Arrays for Data Work)](#5-numpy-arrays-for-data-work) | 0/8 |
| 6 | [Arrays & Hashing](#6-arrays--hashing) | 2/10 |
| 7 | [Two Pointers](#7-two-pointers) | 1/7 |
| 8 | [Sliding Window](#8-sliding-window) | 0/6 |
| 9 | [Prefix Sum](#9-prefix-sum) | 0/3 |
| 10 | [Stack](#10-stack) | 0/4 |
| 11 | [Binary Search](#11-binary-search) | 0/6 |
| 12 | [Sorting & Intervals](#12-sorting--intervals) | 0/5 |
| 13 | [Heap / Top-K](#13-heap--top-k) | 0/7 |
| 14 | [Linked List](#14-linked-list) | 0/5 |
| 15 | [Trees](#15-trees) | 0/7 |
| 16 | [Graphs](#16-graphs) | 0/3 |
| 17 | [1-D DP & Greedy](#17-1-d-dp--greedy) | 0/4 |
| 18 | [Testing in Python](#18-testing-in-python) | 0/8 |
| 19 | [Statistical Testing & A/B](#19-statistical-testing--ab) | 0/6 |

## 1. Object-Oriented Python

**Spot it:** Model things as classes: state + behaviour, inheritance, your own exceptions, Python's special methods. · 1/17 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 1 | Class Basics: Gradebook · OOP | Class vs object, __init__, self, instance vs class attributes, @staticmethod, @classmethod, __repr__ / __str__ | Easy | ✅ | [01-object-oriented-python/class-basics-gradebook](01-object-oriented-python/class-basics-gradebook/) |
| 2 | Bank Account · OOP | Class, __init__, methods, @property, custom exception | Easy | 🚧 | [01-object-oriented-python/bank-account](01-object-oriented-python/bank-account/) |
| 3 | Methods and self Lab · OOP | Instance, class and static methods; self vs cls vs no self; calling via instance vs class | Easy | ⬜ |  |
| 4 | Employee Payroll · OOP | Class vs instance attributes, @classmethod, @staticmethod, overriding | Easy | ⬜ |  |
| 5 | Function Call Lab · OOP | Positional / keyword args, defaults, mutable-default trap, *args / **kwargs, keyword-only, unpacking calls | Easy | ⬜ |  |
| 6 | Closures, Lambdas and Functions as Values · OOP | Closures, nonlocal, lambda, passing functions, key= functions, functools.partial | Medium | ⬜ |  |
| 7 | Exceptions: try/except/else/finally Lab · OOP | finally with return / break / continue, cleanup, raise from, exceptions inside finally | Medium | ⬜ |  |
| 8 | Shape Hierarchy · OOP | Inheritance, abstract base class, super(), polymorphism | Easy | ⬜ |  |
| 9 | Multiple Inheritance, MRO and Mixins · OOP | Diamond problem, MRO, super() chain, mixins, isinstance / issubclass, composition vs inheritance | Medium | ⬜ |  |
| 10 | Money Type with Dunder Methods · OOP | __repr__, __eq__, __add__, __lt__, __hash__ | Easy | ⬜ |  |
| 11 | Library Management System · OOP | Composition, custom exception hierarchy, try / except / else / finally | Medium | ⬜ |  |
| 12 | Dataclasses: Validated Records · OOP | @dataclass, field(default_factory), frozen, __post_init__, order, asdict | Easy | ⬜ |  |
| 13 | Custom Iterator and Generator · OOP | __iter__ / __next__, StopIteration, yield | Medium | ⬜ |  |
| 14 | Timer Context Manager · OOP | __enter__ / __exit__, handling exceptions on exit | Medium | ⬜ |  |
| 15 | Retry Decorator with Backoff · OOP | Decorators + exceptions | Medium | ⬜ |  |
| 16 | ETL Pipeline with Abstract Classes · OOP | ABC extract / transform / load stages, template method, registry | Medium | ⬜ |  |
| 17 | Parking Lot Design · OOP | Several classes, inheritance, Enum, exceptions | Medium | ⬜ |  |

## 2. Data Structures from Scratch

**Spot it:** Build the structure yourself: linked list, hash table, stack, queue, tree. · 0/6 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 18 | [Design Linked List](https://leetcode.com/problems/design-linked-list/) · LC 707 | Node class, head pointer, insert / delete at index | Medium | ⬜ |  |
| 19 | [Design HashMap](https://leetcode.com/problems/design-hashmap/) · LC 706 | Buckets + chaining, hash function | Easy | ⬜ |  |
| 20 | [Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) · LC 225 | Stack (LIFO) on top of a queue | Easy | ⬜ |  |
| 21 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) · LC 232 | Queue (FIFO) with two stacks, amortized O(1) | Easy | ⬜ |  |
| 22 | [Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) · LC 622 | Fixed-size list + head / tail indices | Medium | ⬜ |  |
| 23 | Binary Search Tree from Scratch · From scratch | Node class, insert, search, delete, traversals | Medium | ⬜ |  |

## 3. Math & Strings

**Spot it:** Digits with % and //, building or scanning a string, parsing text. · 9/10 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 24 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) · LC 9 | Digit reversal with % and // | Easy | ✅ | [03-math-and-strings/palindrome-number](03-math-and-strings/palindrome-number/) |
| 25 | [Plus One](https://leetcode.com/problems/plus-one/) · LC 66 | Carry from the right | Easy | ✅ | [03-math-and-strings/plus-one](03-math-and-strings/plus-one/) |
| 26 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) · LC 13 | Value map + look-ahead | Easy | ✅ | [03-math-and-strings/roman-to-integer](03-math-and-strings/roman-to-integer/) |
| 27 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) · LC 14 | Vertical / horizontal scan | Easy | ✅ | [03-math-and-strings/longest-common-prefix](03-math-and-strings/longest-common-prefix/) |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) · LC 28 | Substring search: slide and compare | Easy | ✅ | [03-math-and-strings/find-the-index-of-the-first-occurrence-in-a-string](03-math-and-strings/find-the-index-of-the-first-occurrence-in-a-string/) |
| 29 | [Add Binary](https://leetcode.com/problems/add-binary/) · LC 67 | Carry from the right, base 2 | Easy | ✅ | [03-math-and-strings/add-binary](03-math-and-strings/add-binary/) |
| 30 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/) · LC 7 | Digit reversal + overflow check | Medium | ✅ | [03-math-and-strings/reverse-integer](03-math-and-strings/reverse-integer/) |
| 31 | [String Compression](https://leetcode.com/problems/string-compression/) · LC 443 | Run-length encoding, read/write pointers | Medium | ⬜ |  |
| 32 | Parse Log Lines · data Python `DE` | re / split parsing into records | Easy | ✅ | [03-math-and-strings/parse-log-lines](03-math-and-strings/parse-log-lines/) |
| 33 | Descriptive Stats from Scratch · data Python `DS` | Mean, median, mode, std, percentile by hand | Easy | ✅ | [03-math-and-strings/descriptive-stats-from-scratch](03-math-and-strings/descriptive-stats-from-scratch/) |

## 4. Dictionaries (Hash Maps)

**Spot it:** "count", "have I seen this", "map this to that", "group by" → dict methods, defaultdict, Counter. Goal: master the dictionary. · 2/11 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 34 | Word Frequency Counter · data Python | dict.get / Counter, sort by count then word | Easy | ✅ | [04-dictionaries-hash-maps/word-frequency-counter](04-dictionaries-hash-maps/word-frequency-counter/) |
| 35 | [Ransom Note](https://leetcode.com/problems/ransom-note/) · LC 383 | Count letters, decrement and compare (Counter) | Easy | ✅ | [04-dictionaries-hash-maps/ransom-note](04-dictionaries-hash-maps/ransom-note/) |
| 36 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) · LC 387 | Count first, then scan in order | Easy | ✅ | [04-dictionaries-hash-maps/first-unique-character-in-a-string](04-dictionaries-hash-maps/first-unique-character-in-a-string/) |
| 37 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) · LC 205 | Two dicts for a one-to-one mapping | Easy | ⬜ |  |
| 38 | Invert a Dictionary · data Python | setdefault / defaultdict(list), values that repeat | Easy | ⬜ |  |
| 39 | [Subdomain Visit Count](https://leetcode.com/problems/subdomain-visit-count/) · LC 811 `DE` | Split, then add each count to every parent key | Medium | ⬜ |  |
| 40 | Deep Merge of Dictionaries · data Python | Recursive merge with .items(), conflict rules | Medium | ⬜ |  |
| 41 | [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) · LC 380 | Dict of value to index + list, swap with last | Medium | ⬜ |  |
| 42 | Safe Nested Access and Defaults · data Python | .get chains, setdefault, pop(key, default) on JSON-like data | Easy | ⬜ |  |
| 43 | Flatten and Unflatten a Nested Dictionary · data Python `DE` | Recursion with a key prefix; split on "." to rebuild | Medium | ⬜ |  |
| 44 | Join Two Lists of Records on a Key · data Python `DE` | Hash join: index one list by key, then look up (inner and left) | Medium | ⬜ |  |

## 5. NumPy (Arrays for Data Work)

**Spot it:** "no loops", "whole column at once", "rows vs columns", "mask", "matrix" → arrays, axis, broadcasting, boolean masks. · 0/8 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 45 | NumPy Array Basics: Shape, Dtype and Indexing · data Python | ndarray, dtype, reshape, slicing, boolean masks, views vs copies | Easy | ⬜ |  |
| 46 | Vectorize Instead of Looping · data Python | Array arithmetic, np.where, timing a loop against the vectorized version | Easy | ⬜ |  |
| 47 | Broadcasting: Normalize Columns and Rows · data Python | Broadcasting rules, keepdims, z-score and min-max, pairwise distances without loops | Medium | ⬜ |  |
| 48 | Aggregations by Axis and by Group · data Python | sum / mean / std with axis, np.unique(return_inverse), np.bincount, np.add.at | Medium | ⬜ |  |
| 49 | Missing Values and Outliers · data Python | np.isnan, nanmean, nanpercentile, IQR clipping, filling with np.where | Medium | ⬜ |  |
| 50 | Sort, Rank and Search Arrays · data Python | argsort, argpartition for top-k, searchsorted / digitize for binning | Medium | ⬜ |  |
| 51 | Linear Algebra Essentials · data Python `DS` | @ / dot, np.linalg.solve, lstsq line fit, corrcoef | Medium | ⬜ |  |
| 52 | NumPy Capstone: Analyze a Sensor Dataset · data Python | Seeded default_rng simulation, clean, normalize, group, rolling mean with cumsum, outliers | Hard | ⬜ |  |

## 6. Arrays & Hashing

**Spot it:** "Seen before?", "count", "group by" → dict, set, Counter. · 2/10 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 53 | [Two Sum](https://leetcode.com/problems/two-sum/) · LC 1 | Complement lookup in a dict | Easy | ✅ | [06-arrays-and-hashing/two-sum](06-arrays-and-hashing/two-sum/) |
| 54 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) · LC 217 | Set membership | Easy | ✅ | [06-arrays-and-hashing/contains-duplicate](06-arrays-and-hashing/contains-duplicate/) |
| 55 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) · LC 242 | Frequency count (Counter) | Easy | ⬜ |  |
| 56 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) · LC 49 | Group by a canonical key | Medium | ⬜ |  |
| 57 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) · LC 347 | Count + bucket sort | Medium | ⬜ |  |
| 58 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) · LC 238 | Prefix × suffix products | Medium | ⬜ |  |
| 59 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) · LC 128 | Set + start-of-run check | Medium | ⬜ |  |
| 60 | Group-by Aggregate · data Python | defaultdict sum / avg per key | Easy | ⬜ |  |
| 61 | Dedupe Records, Keep Latest · data Python `DE` | Dict by id, keep newest timestamp | Medium | ⬜ |  |
| 62 | Reservoir Sampling · data Python | Uniform sample from a stream | Medium | ⬜ |  |

## 7. Two Pointers

**Spot it:** Sorted input, pairs, in-place edits, palindromes. · 1/7 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 63 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) · LC 26 | Read/write pointers | Easy | ✅ | [07-two-pointers/remove-duplicates-from-sorted-array](07-two-pointers/remove-duplicates-from-sorted-array/) |
| 64 | [Remove Element](https://leetcode.com/problems/remove-element/) · LC 27 | Read/write pointers (filter in place) | Easy | ⬜ |  |
| 65 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) · LC 125 | Converging pointers | Easy | ⬜ |  |
| 66 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) · LC 88 | Merge from the back | Easy | ⬜ |  |
| 67 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) · LC 167 | Converging pointers on sorted input | Medium | ⬜ |  |
| 68 | [3Sum](https://leetcode.com/problems/3sum/) · LC 15 | Sort + fix one + converge | Medium | ⬜ |  |
| 69 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) · LC 11 | Converge, move the shorter side | Medium | ⬜ |  |

## 8. Sliding Window

**Spot it:** Contiguous subarray/substring + longest, shortest, max or "at most k". · 0/6 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 70 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) · LC 121 | Running minimum | Easy | ⬜ |  |
| 71 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) · LC 643 | Fixed-size window | Easy | ⬜ |  |
| 72 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · LC 3 | Variable window + set | Medium | ⬜ |  |
| 73 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) · LC 424 | Variable window + counts | Medium | ⬜ |  |
| 74 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) · LC 567 | Fixed window + frequency match | Medium | ⬜ |  |
| 75 | Moving Average of a Stream · data Python | Fixed window with deque | Easy | ⬜ |  |

## 9. Prefix Sum

**Spot it:** Range sums, running totals, "subarray sums to k". · 0/3 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 76 | [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) · LC 1480 | Cumulative sum | Easy | ⬜ |  |
| 77 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) · LC 724 | Total minus left sum | Easy | ⬜ |  |
| 78 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) · LC 560 | Prefix sum + dict of counts | Medium | ⬜ |  |

## 10. Stack

**Spot it:** Matching pairs, nesting, "next greater / warmer". · 0/4 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 79 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) · LC 20 | Match pairs with a stack | Easy | ⬜ |  |
| 80 | [Min Stack](https://leetcode.com/problems/min-stack/) · LC 155 | Auxiliary min stack | Medium | ⬜ |  |
| 81 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) · LC 150 | Operand stack | Medium | ⬜ |  |
| 82 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) · LC 739 | Monotonic decreasing stack | Medium | ⬜ |  |

## 11. Binary Search

**Spot it:** Sorted input, "find the position", "smallest value that works", O(log n). · 0/6 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 83 | [Binary Search](https://leetcode.com/problems/binary-search/) · LC 704 | lo / hi template | Easy | ⬜ |  |
| 84 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) · LC 35 | Lower bound (first ≥ target) | Easy | ⬜ |  |
| 85 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) · LC 69 | Binary search on the answer | Easy | ⬜ |  |
| 86 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) · LC 875 | Binary search on the answer | Medium | ⬜ |  |
| 87 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) · LC 33 | Find the sorted half | Medium | ⬜ |  |
| 88 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) · LC 981 `DE` | bisect on timestamps | Medium | ⬜ |  |

## 12. Sorting & Intervals

**Spot it:** Overlapping ranges, schedules, sessions → sort by start, then sweep. · 0/5 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 89 | [Sort Array by Increasing Frequency](https://leetcode.com/problems/sort-array-by-increasing-frequency/) · LC 1636 | Custom sort key | Easy | ⬜ |  |
| 90 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) · LC 56 | Sort by start + merge | Medium | ⬜ |  |
| 91 | [Insert Interval](https://leetcode.com/problems/insert-interval/) · LC 57 | Before / overlap / after sweep | Medium | ⬜ |  |
| 92 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) · LC 435 | Greedy by end time | Medium | ⬜ |  |
| 93 | Sessionize User Events · data Python | Sort by user + time, split on a gap | Medium | ⬜ |  |

## 13. Heap / Top-K

**Spot it:** "k largest / smallest / closest / most frequent", streaming median, merging sorted data. · 0/7 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 94 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) · LC 703 | Min-heap of size k | Easy | ⬜ |  |
| 95 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) · LC 215 | heapq (or quickselect) | Medium | ⬜ |  |
| 96 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) · LC 973 | Heap keyed by distance | Medium | ⬜ |  |
| 97 | [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) · LC 692 | Counter + heap with tie-break | Medium | ⬜ |  |
| 98 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) · LC 295 `DS` | Two heaps | Hard | ⬜ |  |
| 99 | Top-K Words in a Large File · data Python `DE` | Generator chunks + Counter.most_common | Medium | ⬜ |  |
| 100 | Merge Sorted Files · data Python `DE` | k-way merge with heapq.merge | Medium | ⬜ |  |

## 14. Linked List

**Spot it:** Node pointers: reverse, detect a cycle, merge. · 0/5 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 101 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) · LC 206 | prev / curr pointer flip | Easy | ⬜ |  |
| 102 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) · LC 21 | Dummy head merge | Easy | ⬜ |  |
| 103 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) · LC 141 | Fast / slow pointers | Easy | ⬜ |  |
| 104 | [LRU Cache](https://leetcode.com/problems/lru-cache/) · LC 146 `DE` | Dict + doubly linked list (OrderedDict) | Medium | ⬜ |  |
| 105 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) · LC 23 | Heap of list heads | Hard | ⬜ |  |

## 15. Trees

**Spot it:** Hierarchies and nested data, "depth", "level by level". · 0/7 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 106 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) · LC 104 | Recursive DFS | Easy | ⬜ |  |
| 107 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) · LC 226 | Recursive swap | Easy | ⬜ |  |
| 108 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) · LC 102 | BFS with a queue | Medium | ⬜ |  |
| 109 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) · LC 98 | DFS with min / max bounds | Medium | ⬜ |  |
| 110 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) · LC 235 | Walk using the BST property | Medium | ⬜ |  |
| 111 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) · LC 230 | In-order traversal | Medium | ⬜ |  |
| 112 | Flatten Nested JSON · data Python `DE` | Recursive DFS over dicts and lists | Medium | ⬜ |  |

## 16. Graphs

**Spot it:** Grids, connections, dependencies and run order. · 0/3 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 113 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) · LC 200 | Count components (DFS / BFS) | Medium | ⬜ |  |
| 114 | [Course Schedule](https://leetcode.com/problems/course-schedule/) · LC 207 | Cycle detection in a DAG | Medium | ⬜ |  |
| 115 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) · LC 210 `DE` | Topological sort (Kahn's BFS) | Medium | ⬜ |  |

## 17. 1-D DP & Greedy

**Spot it:** "Number of ways", best total over choices, overlapping subproblems; greedy "farthest reach". Rarely asked for DS / DE beyond these. · 0/4 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 116 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) · LC 70 | Fibonacci-style DP | Easy | ⬜ |  |
| 117 | [House Robber](https://leetcode.com/problems/house-robber/) · LC 198 *(optional)* | Take / skip DP | Medium | ⬜ |  |
| 118 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) · LC 53 *(optional)* | Kadane's algorithm | Medium | ⬜ |  |
| 119 | [Jump Game](https://leetcode.com/problems/jump-game/) · LC 55 | Greedy farthest reach | Medium | ⬜ |  |

## 18. Testing in Python

**Spot it:** Prove code works: assertions, fixtures, mocks, data checks. Do 1–2 a week alongside the DSA groups. · 0/8 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 120 | pytest Basics · testing | assert, pytest.raises, @pytest.mark.parametrize with ids | Easy | ⬜ |  |
| 121 | Fixtures and File I/O · testing `DE` | @pytest.fixture, conftest.py, tmp_path for a CSV cleaner | Easy | ⬜ |  |
| 122 | Mocking External Calls · testing `DE` | monkeypatch / unittest.mock for an API client with retries | Medium | ⬜ |  |
| 123 | Testing pandas Transforms · testing | pandas.testing.assert_frame_equal, edge-case DataFrames | Medium | ⬜ |  |
| 124 | Data Quality Checks · testing `DE` | Schema, nulls, duplicates and ranges as reusable checks | Medium | ⬜ |  |
| 125 | Testing Time-Dependent Code · testing `DE` | Inject the clock instead of calling now() | Medium | ⬜ |  |
| 126 | Markers, Coverage and CI · testing | @pytest.mark, pytest-cov, GitHub Actions | Easy | ⬜ |  |
| 127 | Property-Based Testing · testing *(optional)* | hypothesis: generate inputs, check invariants | Medium | ⬜ |  |

## 19. Statistical Testing & A/B

**Spot it:** "Is this difference real?": p-values, confidence intervals, power. Core for DS interviews; 1–2 a week. · 0/6 solved

| # | Problem | Pattern | Difficulty | Status | Solution |
|--:|---|---|---|:-:|---|
| 128 | A/B Test: Conversion Rates · stats `DS` | Two-proportion z-test from scratch, checked with statsmodels | Medium | ⬜ |  |
| 129 | A/B Test: Revenue per User · stats `DS` | Welch's t-test for a continuous metric | Medium | ⬜ |  |
| 130 | Sample Size and Power · stats `DS` | Power calculation for a minimum detectable effect | Medium | ⬜ |  |
| 131 | Bootstrap and Permutation Tests · stats `DS` | Resampling confidence interval and p-value | Medium | ⬜ |  |
| 132 | Chi-Square Test of Independence · stats `DS` | Contingency table, expected counts | Easy | ⬜ |  |
| 133 | A/B Test End to End · stats `DS` | SRM check, analysis, decision; peeking and multiple comparisons | Medium | ⬜ |  |
