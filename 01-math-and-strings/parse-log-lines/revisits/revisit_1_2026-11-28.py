"""
Parse Log Lines | Revisit 1 (Saturday 2026-11-28)
Topic: Strings | Difficulty: Easy
No LeetCode page (data Python problem, roadmap #9).

Each line of an application log looks like this:

    2026-11-24 10:41:07 ERROR [auth] Invalid token for user=42

    <date> <time> <LEVEL> [<service>] <message>

Write parseLogs(lines) that turns a list of such lines into a list of records,
in the same order as the input:

    {"timestamp": "2026-11-24T10:41:07", "level": "ERROR",
     "service": "auth", "message": "Invalid token for user=42"}

A line is VALID when all of these hold (anything else is skipped, not an error):
- Surrounding whitespace, including a trailing newline, is ignored.
- The parts are separated by single spaces.
- date is YYYY-MM-DD and time is HH:MM:SS, and together they are a real
  date and time (2026-02-30 or 25:00:00 are invalid). The record's
  "timestamp" is that moment in ISO format: "2026-11-24T10:41:07".
- LEVEL is one of DEBUG, INFO, WARNING, ERROR, CRITICAL (uppercase).
- service is inside square brackets and is non-empty, with no spaces.
- message is everything after "] ", is non-empty, and may itself contain
  spaces, brackets or colons.
Blank lines are skipped too.

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- split: Approach 1, Split
- regex: Approach 2, Regular expression
Run the tests: pytest 01-math-and-strings/parse-log-lines -k revisit -v

Approach 1: Split | Time: O(?) | Space: O(?) | Result: TODO
Approach 2: Regular expression | Time: O(?) | Space: O(?) | Result: TODO
Fill in the results (clean / needed help) when you are done.
"""

from datetime import datetime
import re


class Solution:
    def parseLogs_split(self, lines: list[str]) -> list[dict]:
        """Approach 1: Split."""
        # TODO: write your solution here
        raise NotImplementedError

    def parseLogs_regex(self, lines: list[str]) -> list[dict]:
        """Approach 2: Regular expression."""
        # TODO: write your solution here
        raise NotImplementedError

    @staticmethod
    def _validate(lines: list[str]) -> None:
        # TODO: write the validation here, then call it first in each method
        raise NotImplementedError


if __name__ == "__main__":
    s = Solution()
    lines = ["2026-11-24 10:41:07 ERROR [auth] Invalid token for user=42", "not a log line"]
    # parseLogs_split
    print(s.parseLogs_split(lines))   # [{'timestamp': '2026-11-24T10:41:07', 'level': 'ERROR', 'service': 'auth', 'message': 'Invalid token for user=42'}]
    # parseLogs_regex
    print(s.parseLogs_regex(lines))   # [{'timestamp': '2026-11-24T10:41:07', 'level': 'ERROR', 'service': 'auth', 'message': 'Invalid token for user=42'}]
