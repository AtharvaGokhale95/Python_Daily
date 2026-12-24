# Python Cheat Sheet

The less-common Python used in this repo, for quick review before interviews. New items are added as new problems are solved.

## Built-ins

**`all(iterable)`**: `True` if every item is truthy (and `True` for an empty iterable). Stops at the first `False`. `any()` is the opposite: `True` if at least one item is truthy.
```python
all(isinstance(x, int) for x in nums)
```

**`isinstance(value, type)`**: `True` if `value` is that type or a subclass. Accepts a tuple of types: `isinstance(x, (int, float))`.
Gotcha: `bool` is a subclass of `int`, so `isinstance(True, int)` is `True`. Use `isinstance(x, int) and not isinstance(x, bool)` to reject it.

**`type(value).__name__`**: the type's name as text, handy in error messages.
```python
type("123").__name__   # 'str'
```

**`repr(value)`**: developer-facing text; strings keep their quotes.
```python
repr("3")   # "'3'"
str("3")    # '3'
```

**`reversed(seq)`**: walks a sequence backwards lazily, without copying it. `reversed(range(n))` gives `n-1, ..., 0` (same as `range(n - 1, -1, -1)`).

**`str.startswith(prefix)` / `str.endswith(suffix)`**: `True` if the string begins/ends with it. Accepts a tuple to test several at once: `name.endswith((".py", ".md"))`. Every string starts with `""`.

**`str.find(sub)` / `str.index(sub)`**: index of the first occurrence of `sub`. When it's missing, `find()` returns `-1` but `index()` raises `ValueError`. Both take optional `start, end`; `rfind()` / `rindex()` search from the right. To just test presence, use `sub in s`.
```python
"sadbutsad".find("sad")   # 0
"leetcode".find("leeto")  # -1
"leetcode".index("leeto") # ValueError: substring not found
```

**`min(items, key=len)` / `max(..., key=...)`**: `key` picks what to compare by and returns the original item: `min(["flow", "fl", "flower"], key=len)` → `'fl'`.

**`min(iterable)` / `max(iterable)` / `sum(iterable)`**: also work on a generator or a list comprehension: `min(v for v, c in counts.items() if c == top)` is the smallest of the tied values (square brackets are optional). `max(d.values())` is the largest value stored in a dict.

**`/` always returns a float**: `5 / 2` → `2.5` and even `4 / 2` → `2.0`; `//` is integer division (rounds down). `float(x)` turns an int into a float. Powers: `x ** 2` squares, `x ** 0.5` is a square root (same as `math.sqrt(x)`).

**`statistics` module**: `fmean(data)` (always a float, fast) vs `mean(data)` (keeps the input type); `median(data)` (an odd count returns the item itself, so an int stays an int); `multimode(data)` returns a **list of every** most frequent value (`mode(data)` gives only the first); `stdev` (n - 1) vs `pstdev` (n); `quantiles(data, n=100, method="inclusive")` returns 99 cut points, the 1st to 99th percentile (numpy's default linear rule), so `cuts[q - 1]` is the q-th percentile, with the 0th and 100th being `min` and `max`.
Gotcha: `cuts[-1]` is not an error, it is the last item (the 99th percentile): a negative index counts from the end. `StatisticsError` is a subclass of `ValueError`.

**Sort by several keys: `sorted(d.items(), key=lambda item: (-item[1], item[0]))`**: the key returns a tuple, and tuples compare left to right, so this sorts by count high to low (the minus flips a number into descending order) and breaks ties alphabetically. `lambda x: ...` is a one-expression unnamed function. (For a non-number you want descending, use `reverse=True` or two stable sorts.)

**`str.strip(chars)`**: removes any of `chars` from both ends only, never the middle: `"'don't'".strip("'")` → `"don't"`. `lstrip` / `rstrip` do one end.

**`map(function, iterable)`**: applies the function to every item and returns a **lazy iterator**; wrap it in `list(...)` to get a list. It can only be consumed once.
```python
list(map(int, "130"))          # [1, 3, 0]
"".join(map(str, [1, 2, 9]))   # '129'
```

**`enumerate(iterable, start=0)`**: index and value together.
```python
for i, num in enumerate(nums): ...
```

## f-strings

**`{value!r}`**: inserts `repr(value)` instead of `str(value)`.
```python
f"{x!r}"   # '121' for the string "121", 121 for the int
```

**`{value:spec}`**: format spec. `,` adds thousands separators; `.2f` gives 2 decimals.
```python
f"{100000:,}"     # '100,000'
f"{3.14159:.2f}"  # '3.14'
```

An f-string with no `{ }` works, but the `f` does nothing.

## Expressions

**Generator expression `(expr for x in items)`**: produces values one at a time with no list built. Parentheses can be dropped when it's the only argument.
```python
sum(x * x for x in nums)
```

**Conditional expression `A if cond else B`**: picks one of two values in one line.
```python
label = f"<{len(nums):,} ints>" if len(nums) > 10 else repr(nums)
```

**Truthiness**: empty containers (`[]`, `""`, `{}`, `set()`), `0` and `None` are falsy, so `if not strs:` means "if `strs` is empty". Use `is None` when you only mean `None`.

**Short-circuit `and` / `or`**: the right side isn't evaluated if the left side already decides the result.
```python
isinstance(nums, list) and len(nums) > 10   # len() only runs on a list
```

**Chained comparison `a <= x <= b`**: means `a <= x and x <= b`, with `x` evaluated once.
```python
all(0 <= d <= 9 for d in digits)
```

**`==` vs `is`**: `==` asks "are the values equal?"; `is` asks "is it the very same object?". Compare values with `==`; keep `is` for `None`, `True` and `False` (`if x is None`).
Gotcha: equal ints are not always the same object: only small ints (-5 to 256) are shared, so `int("1000") is int("1000")` is `False` while `==` is `True`.

**Return a comparison directly**: a comparison is already `True` or `False`.
```python
return s == s[::-1]
```

**`abs(x)`**: the absolute value (drops the sign): `abs(-123)` → `123`. Handy to work on the digits of a negative number and put the sign back at the end: `-n if x < 0 else n`.

**`**` binds tighter than a unary minus**: `-2**31` means `-(2**31)` = `-2147483648`, while `(-2)**31` raises the base to the power first. Same trap: `-2**2` is `-4`, `(-2)**2` is `4`.

**32-bit range**: a signed 32-bit integer runs from `-2**31` to `2**31 - 1` (`-2147483648` to `2147483647`). Python ints never overflow, so when a problem says "return 0 if it overflows", check the finished result yourself: `if -2**31 <= result <= 2**31 - 1:`.

**Floor division `//` and modulo `%`**: `n % 10` is the last digit and `n // 10` drops it, so you can take a number apart digit by digit without a string. Build a reversed number with `rev = rev * 10 + digit`.
Gotcha: `//` rounds **down**, not toward zero, so with negatives `-7 // 2 == -4` and `-7 % 10 == 3`. Handle negatives first. `divmod(n, 10)` returns both at once: `(n // 10, n % 10)`.
```python
1234 % 10    # 4
1234 // 10   # 123
```

## Sequences and dicts

**Lists are passed by reference**: a function gets the same list object, so `nums[i] = x` inside it changes the caller's list. That's how "in place" works. Reassigning the name (`nums = [...]`) does not affect the caller.
Copy first if you need the original: `list(nums)`, `nums[:]` or `nums.copy()` (all shallow copies).

**List `+` and `*`**: `[1] + digits` builds a **new** list (O(n)); `[0] * 3` gives `[0, 0, 0]`.
Gotcha: `[[]] * 3` repeats the **same** inner list three times, so changing one changes all; use `[[] for _ in range(3)]`.

**Slicing `seq[start:stop:step]`**: `stop` is excluded. `[::-1]` returns a reversed copy.
```python
"12345"[1:3]   # '23'
"12345"[::-1]  # '54321'
```

**Every pair `i < j` with two loops**: the inner loop starts one past the outer index, so each pair is visited once and no element meets itself. n items give n(n - 1) / 2 pairs, which is O(n^2). A `return` inside the inner loop leaves **both** loops and the function.
```python
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] == nums[j]:
            return True
return False                       # after both loops: no pair matched
```
`itertools.combinations(nums, 2)` yields the same pairs without index bookkeeping: `any(a == b for a, b in combinations(nums, 2))`.

**`sorted(iterable)` vs `list.sort()`**: `sorted(nums)` returns a **new** sorted list and leaves `nums` alone; `nums.sort()` sorts the list in place and returns `None`, so `x = nums.sort()` leaves `x` as `None`. Both take O(n log n) time (Timsort, which is close to O(n) on data that is already sorted). Use `sorted()` when the caller's list must stay unchanged. Both accept `reverse=True` and `key=...`.
```python
sorted([3, 1, 2])          # [1, 2, 3], original untouched
nums = [3, 1, 2]
nums.sort()                # nums is now [1, 2, 3]; the call itself returned None
```

**Compare each item with the one before it**: `for i in range(1, len(seq)):` starts at the second item, so `seq[i - 1]` is always valid; a list of 0 or 1 items makes the range empty and the loop never runs. After sorting, equal values are neighbours, so `seq[i] == seq[i - 1]` finds duplicates. Same idea in one line: `any(a == b for a, b in zip(seq, seq[1:]))`.

**`set()`**: unordered unique values with O(1) average `in`, `.add(x)` and `.discard(x)`. `{}` is an empty dict, so an empty set must be `set()`.
Order-preserving dedupe in one line: `list(dict.fromkeys(nums))` (dicts keep insertion order).

**`key in dict`**: checks keys, in O(1) time on average, which is why a dict turns an O(n²) search into O(n).
Gotcha: `x in list` is **O(n)**, because it scans the list. Inside a loop that makes the whole thing O(n²); use a `set` or `dict` when you only need membership. Use `not in` for the opposite check.
```python
seen = {}            # {} is an empty dict; an empty set is set()
seen[num] = i        # add or overwrite
if target - num in seen: ...
```

**`dict.get(key, default)`, `.items()`, `.values()`**: `d.get(k, 0)` reads a key without a `KeyError` (the default when it's missing), the counting idiom is `count[v] = count.get(v, 0) + 1`. `.items()` gives `(key, value)` pairs to unpack in a loop or comprehension; `.values()` just the values.

**Linear interpolation with `divmod`**: `lo, rem = divmod(q * (n - 1), 100)` splits a position into the index below (`lo`) and the hundredths of the way to the next one (`rem`); `s[lo] + (s[lo + 1] - s[lo]) * rem / 100` blends the two neighbours. Cap `lo + 1` at `n - 1`.

**Variable type hint:** `seen: dict[int, int] = {}` documents keys → values. It isn't enforced at runtime.

**Digit separator:** `100_000 == 100000`.

**Build strings with `"".join(...)`**: `"".join(map(str, [1, 2, 9]))` gives `'129'`. `s += ...` in a loop works but `join` is the idiomatic, guaranteed-linear way.

**`int` ↔ `str` limit**: Python refuses to convert ints with more than 4,300 digits to or from a string (`ValueError: Exceeds the limit (4300)...`). `sys.set_int_max_str_digits(0)` removes the limit. Arithmetic itself has no size limit. Bases that are powers of 2 (binary, octal, hex) are exempt.

**`int(text, base)`**: reads text in another base: `int("100", 2)` → `4`, `int("ff", 16)` → `255`. Lenient: it also accepts spaces around the digits, `_` between them and a matching prefix (`int(" 1_0 ", 2)` → `2`, `int("0b100", 2)` → `4`), so validate first if those should be errors. Base `0` reads the base from the prefix: `int("0x1f", 0)` → `31`.

**`bin(n)` / `oct(n)` / `hex(n)`**: number → text **with a base prefix**, the way you'd write it in code: `bin(4)` → `'0b100'`, `hex(255)` → `'0xff'`. Without the prefix: `format(4, "b")` or `f"{4:b}"` → `'100'` (`"#b"` adds it back). Slicing `bin(n)[2:]` breaks for negatives (`bin(-4)` is `'-0b100'`).

**`str.split(sep, maxsplit)`**: cuts at most `maxsplit` times, so the last piece keeps the rest of the string, separators included: `"a b c d".split(" ", 2)` → `['a', 'b', 'c d']`. With an explicit `" "`, two spaces in a row give an empty string (`"a  b".split(" ")` → `['a', '', 'b']`); `split()` with no argument splits on any run of whitespace and drops empties.

**`str.zfill(width)`**: pads a string with leading `"0"`s up to `width` (keeps a leading sign): `"11".zfill(4)` → `'0011'`. Handy for lining up two numbers digit by digit. Same as `s.rjust(width, "0")` for unsigned strings.

**`str.removeprefix(p)` / `str.removesuffix(s)`** (3.9+): removes `p` from the start only if it's there, otherwise returns the string unchanged: `"0b100".removeprefix("0b")` → `'100'`. Unlike `lstrip("0b")`, which strips any mix of those *characters* (`"0b0011".lstrip("0b")` → `'11'`).

**Don't shadow built-ins**: `list = []`, `str = ...`, `sum = 0` hide the real `list()`, `str()`, `sum()` in that scope; a later `list(x)` then fails with `'list' object is not callable`.

## Errors and testing

**`raise`** and which error to use:
| Exception | When |
|---|---|
| `TypeError` | wrong type (a string where an int was expected) |
| `ValueError` | right type, unusable value (no valid answer) |
| `AssertionError` | an `assert` failed, or a test failed by hand |
| `NotImplementedError` | placeholder for unwritten code |

**`assert condition, message`**: does nothing if the condition is true; otherwise raises `AssertionError(message)`.
```python
assert result == expected, f"got {result}, expected {expected}"
```

**`try / except / else`**: `except` runs only if that error was raised; `else` runs only if **no** error was raised.
```python
try:
    result = s.twoSum(nums, target)   # assign inside try
except ValueError as e:               # `as e` binds the error; {e} is its message
    print(f"PASS -> {e}")
else:
    raise AssertionError(f"FAIL -> returned {result}")
```
Exception classes are ordinary values, so `except exc:` works with `exc` holding `ValueError`.

**pytest: `parametrize`, `pytest.param`, `pytest.raises`**: one test function runs once per row of data. Stacking two `parametrize` decorators runs every combination. `pytest.param(value, expected, id="name")` gives a row a readable name; `ids=repr` names rows from the value itself. `pytest.raises(Error)` passes only if the code inside the `with` block raises that error.
```python
@pytest.mark.parametrize("nums, expected", [
    pytest.param([1, 2, 1], True, id="duplicate"),
    pytest.param([], False, id="empty"),
])
def test_cases(nums, expected):
    assert solve(nums) is expected      # `is` needs a real bool; `1 == True` would pass `==`

def test_bad_input():
    with pytest.raises(TypeError):
        solve("123")
```

## Dates

**`re` module basics**: `re.findall(pattern, text)` returns a list of every match, left to right (with a character class like `[a-z0-9']+` it splits text into words). `re.fullmatch(pattern, text)` returns a match only if the **whole** text fits (`re.match` checks just the start, `re.search` looks anywhere); no match gives `None`, so test `if match is None`. Write patterns as raw strings `r"..."` so backslashes survive. Pieces: `\d` digit, `\S` non-whitespace, `.` any character, `+` one or more, `{4}` exactly four, `A|B` either, `\[` a literal bracket, `(...)` a group. A **named group** `(?P<level>ERROR|INFO)` is read back with `match['level']` (same as `match.group('level')`). Adjacent string literals are joined, so a long pattern can be split over lines with comments.

**`datetime.strptime(text, format)`**: text → `datetime`; raises `ValueError` if the text doesn't match or isn't a real moment (`2026-02-30`, `25:00:00`). Codes: `%Y` year, `%m` month, `%d` day, `%H` hour (24h), `%M` minute, `%S` second. Lenient: `%m`/`%d`/`%H` also accept ONE digit (`"2026-1-5"` passes), so check lengths/shape first. Slow (~10–25 µs a call).
```python
from datetime import datetime
datetime.strptime("2026-11-24 10:41:07", "%Y-%m-%d %H:%M:%S")
```

**`dt.isoformat()` / `datetime.fromisoformat(text)`**: `datetime` ↔ ISO text `"2026-11-24T10:41:07"`. `fromisoformat` is ~50× faster than `strptime` when the text is already ISO. `dt.strftime(format)` goes the other way with any format.

## Structure

**Module-level constant**: a name defined at the top of the file, outside the class, in CAPS by convention (`LEVELS = {"DEBUG", ...}`): built once when the file is imported, shared by every call. A **set** makes `level in LEVELS` O(1).

**`-> dict | None`** (3.10+): the function returns a dict or `None`. `X | None` is the modern spelling of `Optional[X]`. Check the result with `if record is not None:` (not `if record:`, which also skips an empty dict).

**Class attribute**: a variable defined in the class body (not in `__init__`) is shared by every instance; read it as `self.NAME` or `ClassName.NAME`. Good for constant lookup tables: `VALUES = {"I": 1, "V": 5}`. Assigning `self.NAME = ...` creates an instance attribute that hides it.

**`@staticmethod`**: a method that doesn't take `self`, because it only uses its arguments, like `_validate`.

**`@classmethod` and `cls`**: a method whose first parameter is the class it was called on (`cls`), not an object (`self`). `Gradebook.from_dict(...)` gets `cls = Gradebook`, and on a subclass it gets that subclass, so `cls(...)` builds the right type. Used for alternative constructors ("make an object from something else").

**`@property` (read-only attribute)**: a method you read like an attribute, without parentheses. `@property` on `def balance(self): return self._balance` makes `acct.balance` run that method. With no setter, `acct.balance = 5` raises `AttributeError`. Keep the real data in a private attribute (`self._balance`) and write to that one inside the class: a getter that returns `self.balance` would call itself forever. A setter is added with `@balance.setter` (same name, getter first) and runs on assignment, so it can validate.

**Private attribute `self._x`**: a leading underscore means "internal, don't touch from outside"; Python does not enforce it. The class controls changes by routing them through methods (`deposit`, `withdraw`). `self.__x` (two underscores) triggers name mangling and is rarely needed.

**Custom exception**: `class InsufficientFundsError(Exception): pass` (a docstring is enough as the body). The parentheses mean inheritance, so it behaves like any exception: `raise InsufficientFundsError("message")`, `except InsufficientFundsError as e:`, `str(e)` is the message. Subclass `ValueError` instead of `Exception` when callers should be able to catch it with `except ValueError`.

**Dunder methods `__len__`, `__repr__`, `__str__`**: Python calls them for you. `len(obj)` runs `obj.__len__()` (return an int), `repr(obj)` runs `__repr__` (developer text, e.g. `Gradebook('Math', students=2)`) and `str(obj)` / `print(obj)` runs `__str__` (friendly text). Inside the class `len(self)` also works once `__len__` exists. Without `__str__`, `print` falls back to `__repr__`.

**`self` and instance attributes**: `self.x = x` in `__init__` stores a value on that one object; every method of the object reads it as `self.x`. Two objects never share their attributes (unless the attribute is a class attribute).

**Instance attribute hides a class attribute**: reading `self.X` looks on the object first, then on the class. `self.X = value` always creates/changes the instance attribute (it never changes the class one), so `self.PASS_MARK = 60` hides the shared `PASS_MARK` for that object only. To change the shared value write `ClassName.X = value`; `self.counter += 1` does NOT update a class counter, use `ClassName.counter += 1`.

**Leading underscore `_validate`**: marks a method as internal by convention. Python doesn't enforce it.

**`if __name__ == "__main__":`**: runs only when the file is executed directly, not when it's imported. Tests go here.

**Docstring sections (Google style):** `Args:` (each parameter as `name (type): description`), `Raises:` (each exception and when), `Returns:` (what comes back).

**`defaultdict(int)`** (`from collections import defaultdict`): a dict that creates a missing key by calling the factory (`int()` → `0`, `list()` → `[]`) the first time you read it, so `counts[k] += 1` and `groups[k].append(v)` need no `if`/`.get`. Reading a missing key *adds* it; use `k in d` to check without adding.

**`Counter(iterable)`** (`from collections import Counter`): counts every item in one call and returns a dict subclass `{item: count}`; a missing key reads as `0` without being added. `.most_common(n)` gives `(item, count)` pairs, highest first, but equal counts stay in first-appearance order, so sort with `key=lambda item: (-item[1], item[0])` when ties must be alphabetical.

**List comprehension with a filter**: `[expr for x in iterable if cond]` builds a list in one line; the `if` keeps only the items where `cond` is truthy (an empty string counts as false).

**`Counter - Counter`**: subtracting two Counters works key by key and keeps only the **positive** results, so `Counter("aab") - Counter("ba")` is `Counter({'a': 1})`, the letters the second one is short of; an empty result (falsy) means nothing is missing. The method `a.subtract(b)` keeps zero and negative counts instead.

**`str.count(sub)` and `set(string)`**: `"banana".count("a")` is `3` (non-overlapping matches; `0` if absent). `set("aab")` is `{'a', 'b'}`, the distinct characters in no particular order, handy for "do this once per distinct letter".

**`ord(ch)` and `[0] * n`**: `ord("a")` is `97` (the character's code; lower-case letters are consecutive up to `ord("z")` = `122`), so `ord(ch) - ord("a")` maps a-z to 0-25, a list index. `[0] * 26` is a list of 26 zeros (fine for numbers; for a list of lists it would repeat the same inner list). A negative index counts from the end, so an unchecked letter outside a-z can silently hit the wrong slot.

**`bool` arithmetic (counting conditions)**: `True` is `1` and `False` is `0`, so `(a == "1") + (b == "1") + (c == "1")` counts how many of the three are `"1"` (0 to 3) without any `int()`. `sum(x == "1" for x in items)` does the same for a whole sequence.
