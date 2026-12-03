# Terminal commands I use

Run every command from the repo root (`Python_Daily/`) with the virtual environment active. Add new commands here as I learn them.

## 0. Start a terminal session

```bash
cd ~/Documents/GitHub/Python_Daily
source .venv/bin/activate          # the prompt now starts with (.venv)
deactivate                         # leave the environment when done
pip install -r requirements.txt    # only the first time, or after requirements.txt changes
```

## 1. Run a .py file directly

```bash
python reverse-integer/solution_1_string_reversal.py
```

Python runs the file top to bottom and stops. It prints something only if the file prints something.

A solution file in this repo holds just `class Solution`, so running it shows nothing. To see output, add a block at the bottom:

```python
if __name__ == "__main__":
    s = Solution()
    print(s.reverse(123))     # 321
    print(s.reverse(-120))    # -21
```

`if __name__ == "__main__":` is true only when I run the file myself (`python file.py`). It is false when another file imports it, which is what pytest does, so this block never runs during tests.

## 2. Run the tests with pytest

```bash
pytest                                       # every problem
pytest reverse-integer                       # one problem folder
pytest reverse-integer -v                    # one line per test
pytest reverse-integer -v -k solution_1      # only tests with "solution_1" in their name
pytest reverse-integer -v -k "solution_2 and bad_inputs"      # both words must be in the name
pytest reverse-integer/test_reverse_integer.py::test_bad_inputs -v     # one test function
pytest reverse-integer -x                    # stop at the first failure
pytest reverse-integer -s                    # show print() output from inside the code
```

- Point pytest at the **folder** (or the `test_*.py` file). `pytest reverse-integer/solution_1_string_reversal.py` finds 0 tests, because pytest only collects files named `test_*.py`.
- `PASSED`, `FAILED`, or `SKIPPED` (a starter that still raises `NotImplementedError` is skipped).
- A failing test prints the assertion and the line, for example `assert None is False` (the function forgot to `return`) or `DID NOT RAISE`.
- More about how this works: `TESTING_WORKFLOW.md`.

## 3. Try a method by hand with `python -i`

```bash
python -i reverse-integer/solution_1_string_reversal.py
```

`-i` means "run the file, then stay at an interactive prompt (`>>>`) with everything the file defined". Here that is `Solution`. Type calls and put the argument inside the parentheses:

```
>>> Solution().reverse(123)
321
>>> s = Solution()
>>> s.reverse(-120)
-21
>>> s.reverse("123")            # a bad input shows the error
TypeError: x must be an int, got str
>>> exit()                      # or press Ctrl+D
```

Other examples (the argument can be a list, a string, or several values):

```
>>> Solution().parseLogs(["2026-11-24 10:41:07 ERROR [auth] Invalid token"])
>>> Solution().containsDuplicate([1, 2, 3, 1])
>>> Solution().addBinary("11", "1")
```

- After I edit and save the file, **quit (`exit()`) and start `python -i` again**. A running session keeps the old code it already loaded.
- If the file has an `if __name__ == "__main__":` block, it runs first, then the `>>>` prompt appears.
- `type(value)` shows what a call returned (for example `int` or `str`).

## 4. Quick check of one solution with `check.py`

```bash
python check.py reverse-integer/solution_1_string_reversal.py      # one solution file
python check.py reverse-integer                                    # every approach of one problem
python check.py reverse-integer/solution_1_string_reversal.py --all    # also the large and random checks
```

One line per test case, with the input and the expected result, and the reason for any failure.

## Which one to use

| I want to... | Command |
|---|---|
| see what my function returns for one input | `python -i <file>`, then call it |
| run all the tests for one problem | `pytest <folder> -v` |
| test only one approach | `pytest <folder> -v -k solution_2` |
| quick pass/fail per basic case | `python check.py <file>` |
| run a script that prints | `python <file>` (needs a `__main__` block) |
