"""
Word Frequency Counter | Approach 3: defaultdict(int)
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

Idea: Find the words with a regex and strip apostrophes from each end, as in approach 1, but count in a defaultdict(int): a missing key is created as int() = 0 on first use, so counts[word] += 1 just works with no if/else. Then sort counts.items() with key=lambda item: (-item[1], item[0]) so higher counts come first and ties are alphabetical.
Time: O(n + k log k) | Space: O(n + k)
"""

import re
from collections import defaultdict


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
        
        # A defaultdict(int) calls int() (which returns 0), 
        # stores that under the missing key, and returns it. So += 1 works the first time.
        counts = defaultdict(int)
        
        # Now we don't need the following if loop: as if the final_word doesn't exist in counts, 
        # it will be initialized to 0 and then we can just +1 for the next occurence
        # if final_word in counts:
        #         counts[final_word] += 1
            
        # else:
        #     counts[final_word] = 1 
        
        # syntax: re.findall(pattern, string, flag = 0)
        raw_words = re.findall(r"[a-z0-9']+", text.lower())
        
        for word in raw_words:
            final_word = word.strip("'")
            
            if not final_word:
                continue
            
            # we don't need to check if final_words exists in counts or not
            counts[final_word] += 1
        
        # python compares the key tuple from left to right; so we have item[1] first
        return sorted(counts.items(), key = lambda item : (-item[1], item[0]))
    
        

    @staticmethod
    def _validate(text: str) -> None:
        if not isinstance(text, str):
            raise TypeError(f"text must be a str, got {type(text).__name__}")

if __name__ == "__main__":
    s = Solution()
    print(s.wordFrequency("the cat and the hat. The END!"))
    print(s.wordFrequency(""))