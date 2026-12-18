"""
Word Frequency Counter | Approach 2: dict.get with a default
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

Idea: Find the words with a regex and strip apostrophes from each end, as in approach 1, but count with counts[word] = counts.get(word, 0) + 1: .get returns 0 for a word not seen yet, so no if/else is needed. Then sort counts.items() with key=lambda item: (-item[1], item[0]) so higher counts come first and ties are alphabetical.
Time: O(n + k log k) | Space: O(n + k)
"""

import re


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
        
        counts = {}
        
        # re.findall(pattern, string) -> returns a list of qualifying words
        raw_words = re.findall(r"[a-z0-9']+", text.lower()) 
        # regex: pattern: anything that contains a-z or 0-9 and '
        
        for word in raw_words:
            
            # strip() only removes chars from the ends of the string
            # "hello'"" -> "hello"
            # "'"" -> ""
            final_word = word.strip("'")
            
            if not final_word:
                continue
            
            counts[final_word] = counts.get(final_word, 0) + 1
            
        # counts currently is {'the': 3, 'cat': 1, 'and': 1, 'hat': 1, 'end': 1}
        # we need to now convert this dict into a list and sort it alphabetically is count is same
        return sorted(counts.items(), key  = lambda item: (-item[1], item[0]))
        # syntax of lambda function - lambda parameters: expression
        # item is one tuple in count.items()
        
        # counts.items() gives (word, count) tuples, e.g. ("the", 3).
        # sorted() builds a NEW list from them. Its key= function is called once per
        # tuple (called `item` here) and returns the value to sort by:
        #     item[0] is the word, item[1] is the count
        #     key returned = (-count, word)
        # Python compares these key tuples left to right:
        #   1. -count: sorting is ascending (smallest first), so negating the count
        #      puts the HIGHEST counts first (-3 comes before -1).
        #   2. word: only when two counts are equal does it compare the words,
        #      which gives alphabetical (A to Z) order for ties.
        # The result is the original (word, count) tuples in that order, not the keys.
        # An empty dict gives [], which covers the "no words" rule.

    @staticmethod
    def _validate(text: str) -> None:
        if not isinstance(text, str):
            raise TypeError(f"text must be a str, got {type(text).__name__}")

if __name__ == "__main__":
    s = Solution()
    print(s.wordFrequency("the cat and the hat. The END!"))   # [('the', 3), ('and', 1), ('cat', 1), ('end', 1), ('hat', 1)]
    print(s.wordFrequency(""))   # []
    