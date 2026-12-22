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
Run the tests: pytest 03-math-and-strings/parse-log-lines -k revisit -v

Approach 1: Split | Time: O(c) | Space: O(k) | Result: needed help
Approach 2: Regular expression | Time: O(c) | Space: O(k) | Result: needed help
c = total characters in all lines, k = number of valid lines (records returned).
Overall: needed help (done Mon 2026-12-21, logged for the due Saturday 2026-11-28).
"""

from datetime import datetime
import re
LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}                        # created a set for valid values for levels

class Solution:
    def parseLogs_split(self, lines: list[str]) -> list[dict]:
        """Approach 1: Split."""
        # validate lines
        self._validate(lines)
        
        result = []                                                             # empty list to store the result
        
        for line in lines:                                                      # iterates over each line in lines
            record = self._parse_line_split(line)
            if record is not None:
                result.append(record)
        return result
    
    # create a separate static method which will take a single line as a parameter and return a dict or None
    @staticmethod
    def _parse_line_split(line: str) -> dict | None:
        
        # strip the whitespaces around the line
        # split on blank spaces: date, time, LEVEL, service and message -> 5 parts: split(sep, maxsplit); returns a list
        parts = line.strip().split(" ", 4)
        
        # check if len(parts) = 5: avoid blank values or additional values
        if len(parts) != 5:
            return None
        
        # after confirming that we have 5 parts in line; we will unpack them with its own name
        # enables referring each idx in list by name instead of a number
        # Same as: 
        # date    = parts[0]
        # time    = parts[1]
        # LEVEL   = parts[2]
        # service = parts[3]
        # message = parts[4]
        date, time, LEVEL, service_tag, message = parts
        
        # check for LEVEL: value of LEVEL should be from LEVELS
        if LEVEL not in LEVELS:                                         # LEVELS is a global variable and can be used anywhere in the code
            return None
        
        # check for service: starts and ends with a square bracket; is not empty
        # "[]": takes 2 chars; for service_tag to be not empty, len(service_tag) > 2
        if not (service_tag.startswith("[") and service_tag.endswith("]") and len(service_tag) > 2):
            return None
        
        # date and time check:
        # 1. date is YYYY-MM-DD 
        # 2. time is HH:MM:SS, and together they are a real date and time
        # 3. timestamp is ISO format
        
        # len() check:
        # date: YYYY-MM-DD -> 10 characters
        # time: HH:MM:SS -> 8 charaters
        if len(date) != 10 or len(time) != 8:
            return None
        
        # format check: datetime.strptime(f-string(datetime), format)
        # strptime() checks if the date and time values are real
        # % marks the format code; without it, strptime can't tell which characters are codes and which are plain text to match
        # 1. %Y: 4 digit year; eg: 2026
        # 2. %m: 2 digit month; eg: 01 - 12
        # 3. %d: day of month; eg: 12
        # 4. %H: hour 24 hr; eg: 16
        # 5. %M: minute; eg: 55
        # 6. %S: second; eg: 35
        try:
            moment = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None
        
        # now when all checks are done, return a dict with all valid values as the final return needs a dict for each line in the list
        return {
            "timestamp": moment.isoformat(),
            "level": LEVEL,
            "service": service_tag[1:-1],                               # drops first char "[" and last char "]"
            "message": message,                        
            # Keeing the trailing comma: Adding a new entry later is a one-line change, with no need to touch the previous line
        }
        

    def parseLogs_regex(self, lines: list[str]) -> list[dict]:
        """Approach 2: Regular expression."""
        
        # validate lines:
        self._validate(lines)
        
        result = []                                                     # empty list to store the result
        
        for line in lines:
            record = self._parse_line_regex(line)
            if record is not None:
                result.append(record)
        
        return result
    
    @staticmethod
    def _parse_line_regex(line: str) -> dict | None:
        
        # following checks are done in the regex:
        
        # re.fullmatch(<pattern>, string, flag) -> line.strip() is the string without any leanding or trailing spaces and newline char
        # re.fullmatch() returns a match object -> need a variable to store that object
        match = re.fullmatch(
            # ?P<name>: named group -> gives the capture a name
            # space after each pattern as required
            r"(?P<date>\d{4}-\d{2}-\d{2}) "                     # validate date: YYYY-MM-DD -> \d - matches one digit (0-9); {4} exactly 4 things before it (digits)
            r"(?P<time>\d{2}:\d{2}:\d{2}) "                     # validate time: HH:MM:SS
            r"(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL) "    # validate level
            r"\[(?P<service>\S+)\] "                            # validate service: \S+ matches one or more non-whitespace characters in a row
            r"(?P<message>.+)",                                 # validate message: .+ matches one or more of any character       
            line.strip()
        )
        
        if match is None:
            return None
        
        # I can print the match object as: print(match.group())
        # I can print a particular named group as: print(match.group("level")) -> shortcut: match["level"]
        # copy the match object in a dict: match.groupdict()
        # get named groups into variable: date, time, level, service, message = m.groups()
        
        # the regex checked the shape; strptime checks the date and time are real
        try:
            # datetime.strptime(f-string(datetime), format)
            moment = datetime.strptime(f"{match["date"]} {match["time"]}", "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None
        
        return {
            "timestamp": moment.isoformat(),
            "level": match["level"],
            "service": match["service"],
            "message": match["message"],
        }

    @staticmethod
    def _validate(lines: list[str]) -> None:
        if not isinstance(lines, list):
            raise TypeError(f"lines must be a list, got {type(lines).__name__}")
        if not all(isinstance(line, str) for line in lines):                    # all expects an iterable input
            raise TypeError(f"every element of lines must be a string")
            


if __name__ == "__main__":
    s = Solution()
    
    lines = ["2026-11-24 10:41:07 ERROR [auth] Invalid token for user=42", "not a log line"]
    
    # more lines: the message has several words
    more_lines = [
        "2026-11-24 10:42:15 INFO [db] Query finished in 12 ms",
        "2026-11-24 10:43:00 WARNING [api] Slow response: /users [took 3s]",
        "2026-11-24 10:44:30 DEBUG [cache] key=a:b:c [hit] ratio: 0.92",
        "  2026-11-24 10:45:59 CRITICAL [disk] Out of space on /dev/sda1\n",
        # wrong lines: each one should be skipped
        "",                                                         # blank line
        "   \n",                                                    # only whitespace
        "not a log line",                                           # wrong shape
        "2026-11-24  10:41:07 ERROR [auth] msg",                    # double space between date and time
        "2026-02-30 10:41:07 ERROR [auth] msg",                     # not a real date
        "2026-11-24 25:00:00 ERROR [auth] msg",                     # not a real time
        "2026-1-5 10:41:07 ERROR [auth] msg",                       # date is not YYYY-MM-DD
        "2026-11-24 10:41:07 error [auth] msg",                     # level is not uppercase
        "2026-11-24 10:41:07 TRACE [auth] msg",                     # level is not in the allowed list
        "2026-11-24 10:41:07 ERROR auth msg",                       # service has no brackets
        "2026-11-24 10:41:07 ERROR [auth msg",                      # service has no closing bracket
        "2026-11-24 10:41:07 ERROR [] msg",                         # service is empty
        "2026-11-24 10:41:07 ERROR [au th] msg",                    # service has a space
        "2026-11-24 10:41:07 ERROR [auth] ",                        # message is empty
    ]
    # parseLogs_split
    print(s.parseLogs_split(lines))   # [{'timestamp': '2026-11-24T10:41:07', 'level': 'ERROR', 'service': 'auth', 'message': 'Invalid token for user=42'}]
    print(s.parseLogs_split(more_lines))
    
    # parseLogs_regex
    print(s.parseLogs_regex(lines))   # [{'timestamp': '2026-11-24T10:41:07', 'level': 'ERROR', 'service': 'auth', 'message': 'Invalid token for user=42'}]
    print(s.parseLogs_regex(more_lines))


