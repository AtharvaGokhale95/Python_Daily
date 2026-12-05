"""
Word Frequency Counter | Approach 1: Plain dict with an in check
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

Idea: Find the words with a regex, strip apostrophes from each end, and count them in a plain dict (if the word is already in counts add 1, else set it to 1). Then sort counts.items() with key=lambda item: (-item[1], item[0]) so higher counts come first and ties are alphabetical.
Time: O(n + k log k) | Space: O(n + k)
(n = total words, k = unique words; the n term in Space is the raw word list)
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
        
        # as the text input is a string, A word is a run of letters a-z, digits 0-9 and 
        # apostrophes; anything else (spaces, punctuation, newlines) separates words
        
        # using regex to find the matching words - spaces, punctuations, newlines are handled here
        # we have included "'" for scenarios like didn't
        raw_words = re.findall(r"[a-z0-9']+", text.lower())
        
        counts = {}                         # dict to store each unique words and its count
        
        for word in raw_words:
            
            # strip() only removes chars from the ends of the string 
            final_word = word.strip("'")     # strip single inverted commas at end of the word: hello'       

            if not final_word:                    # strip() will "''" -> ""  : This will be dropped                 
                continue
            
            if final_word in counts:
                counts[final_word] += 1
            
            else:
                counts[final_word] = 1 
        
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
        
        return sorted(counts.items(), key = lambda item: (-item[1], item[0]))
        

    @staticmethod
    def _validate(text: str) -> None:
        if not isinstance(text, str):
            raise TypeError(f"text must be a str, got {type(text).__name__}")


if __name__ == "__main__":
    s = Solution()
    print(s.wordFrequency("the cat and the hat. The END!"))   # [('the', 3), ('and', 1), ('cat', 1), ('end', 1), ('hat', 1)]
    print(s.wordFrequency(""))   # []
