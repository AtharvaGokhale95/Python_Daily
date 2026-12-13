"""
Word Frequency Counter | Approach 4: Counter
Topic: Dictionaries | Difficulty: Easy
No LeetCode page (data Python problem, roadmap #11).

Given a string `text`, count how often each word appears and return a list of
(word, count) tuples, most frequent first; words with the same count are in
alphabetical order.
Example: "the cat and the hat. The END!" ->
    [("the", 3), ("and", 1), ("cat", 1), ("end", 1), ("hat", 1)]

Rules for every approach:
- Counting is case-insensitive: lower-case the text first.
- A word is a run of letters a-z, digits 0-9 and apostrophes; anything else
  (spaces, punctuation, newlines) separates words. Apostrophes at the start or
  end of a word are removed ("'hello'" -> "hello"; "don't" stays "don't"), and
  a word that ends up empty is dropped.
- A text with no words (including "") returns [].
- `text` must be a str: anything else raises TypeError.
Tip: re.findall(r"[a-z0-9']+", text.lower()) gives the raw words; then
.strip("'") each one. Every approach splits the text the same way; they differ
in how they COUNT.

Idea: Find the words with a regex and strip apostrophes from each end (a list comprehension that also drops empty words), then Counter(words) counts everything in one call. Sort counts.items() with key=lambda item: (-item[1], item[0]); most_common() would break ties by first appearance, not alphabetically.
Time: O(n + k log k) | Space: O(n + k)
"""

import re
from collections import Counter


class Solution:
    def wordFrequency(self, text: str) -> list[tuple[str, int]]:
        """Return (word, count) pairs, most frequent first, ties alphabetical.

        Args:
            text (str): Any text (may be empty).

        Raises:
            TypeError: text is not a str.

        Returns:
            A list of (word, count) tuples sorted by count (high to low), then
            by word (A to Z).
        """
        self._validate(text)
        
        raw_words = re.findall(r"[a-z0-9']+", text.lower())
        
        # using list comprehension to strip("'") from each raw_words
        # It builds a list in one line instead of using a loop with .append()
        # syntax for list comprehension: [expression for item in iterable if condition]
        # It reads: "for each item in iterable, compute expression and collect the 
        # results into a list. The if goes at the end and acts as a filter. An item is only included if the condition is true
        words = [word.strip("'") for word in raw_words if word.strip("'")]
        
        # Counter() returns a subclass of dict: Counter({'the': 3, 'cat': 1, 'and': 1, 'hat': 1, 'end': 1})
        counts = Counter(words)
        
        return sorted(counts.items(), key = lambda item: (-item[1], item[0]))

    @staticmethod
    def _validate(text: str) -> None:
        if not isinstance(text, str):
            raise TypeError(f"text must be a str, got {type(text).__name__}")


if __name__ == "__main__":
    s = Solution()
    print(s.wordFrequency("the cat and the hat. The END!"))
    print(s.wordFrequency(""))