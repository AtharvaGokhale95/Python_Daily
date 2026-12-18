"""
Parse Log Lines | Approach 2: Regular expression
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

Idea: One pattern with named groups describes the whole line, and re.fullmatch() checks the line against it in one go (the pattern covers the shape: digit counts, the five levels, the [service] brackets, the single spaces). A match gives the parts as match['date'], match['level'] and so on. The pattern can't know that 2026-02-30 is not a real day, so strptime still checks the date and time are real.
Time: O(total characters), about 6 µs per line | Space: O(output)
"""
import re
from datetime import datetime
LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}                                  # created a set for valid values for levels

class Solution:
    def parseLogs(self, lines: list[str]) -> list[dict]:
        """Return one record per valid log line, in input order; skip the rest.

        Args:
            lines (list[str]): Raw log lines, e.g. read from a file.

        Raises:
            TypeError: lines is not a list, or an element is not a string.

        Returns:
            A list of dicts with the keys "timestamp", "level", "service",
            "message".
        """
        self._validate(lines)
        
        records = []                # empty list that will be returned as a final solution
        
        for line in lines:
            record = self._parse_line(line)
            if record is not None:
                records.append(record)
        return records
        
    @staticmethod
    def _parse_line(line) -> dict | None:       # this function will return a dict or None
        
        # re.fullmatch(<pattern>, string, flag) -> line.strip() is the string without any leanding or trailing spaces and newline char
        match = re.fullmatch(
            
            # we need a added space at the end of each group
            r"(?P<date>\d{4}-\d{2}-\d{2}) "                      # r""" - raw string; ?<date> - Name the group as date 
            r"(?P<time>\d{2}:\d{2}:\d{2}) "                      # names the group - time; 2 digits for HH:MM:SS
            r"(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL) "     # names the group - level; Tha values should be either of the 5
            r"\[(?P<service>\S+)\] "                             # \[ and \]: as services are required to be in between square brackets; name of group - service and \S+ - non whitespace characters
            r"(?P<message>.+)",                                  # name of the group - message; . -> any character; + -> one or more (message can't be empty)
            line.strip()
        )        
        
        if match is None:
            return None
        
        # the regex checked the shape; strptime checks the date and time are real
        try:
            moment = datetime.strptime(f"{match['date']} {match['time']}", "%Y-%m-%d %H:%M:%S")         # space between date and time: added white space
        except ValueError:
            return None
        
        # we need to return a dict
        return{
            'timestamp': moment.isoformat(),            # timestamp in ISO format
            'level': match['level'], 
            'service': match['service'],
            'message': match['message']
        }
            
        

    @staticmethod
    def _validate(lines: list[str]) -> None:
        if not isinstance(lines, list):
            raise TypeError(f"lines must be a list, got {type(lines).__name__}")
        if not all(isinstance(line, str) for line in lines):
            raise TypeError("every element of lines must be a str")


if __name__ == "__main__":
    s = Solution()
    lines = ["2026-11-24 10:41:07 ERROR [auth] Invalid token for user=42", "not a log line"]
    print(s.parseLogs(lines))   # [{'timestamp': '2026-11-24T10:41:07', 'level': 'ERROR', 'service': 'auth', 'message': 'Invalid token for user=42'}]
