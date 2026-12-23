"""
Word Frequency Counter | Revisit 1 (Saturday 2026-12-05)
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

Re-solve EVERY approach from a blank file, without looking at earlier
solutions or notes. One method per approach; they can share `_validate`.
- plain_dict: Approach 1, Plain dict with an in check
- dict_get: Approach 2, dict.get with a default
- defaultdict: Approach 3, defaultdict(int)
- counter: Approach 4, collections.Counter
Run the tests: pytest 04-dictionaries-hash-maps/word-frequency-counter -k revisit -v

Approach 1: Plain dict with an in check | Time: O(n + k log k) | Space: O(n + k) | Result: needed help
Approach 2: dict.get with a default | Time: O(n + k log k) | Space: O(n + k) | Result: needed help
Approach 3: defaultdict(int) | Time: O(n + k log k) | Space: O(n + k) | Result: needed help
Approach 4: collections.Counter | Time: O(n + k log k) | Space: O(n + k) | Result: needed help
n = total words, k = unique words (the n term in Space is the raw word list).
Overall: needed help (done Sat 2026-12-05).
"""

import re
from collections import Counter, defaultdict


class Solution:
    def wordFrequency_plain_dict(self, text: str) -> list[tuple[str, int]]:
        self._validate(text)
        """Approach 1: Plain dict with an in check."""
        # initialize an empty dict
        count_dict = {}
        
        # regex to find all the valid words:
        # counts are case insensitive -> convert the entire string to lower() before counting
        # method returns a list -> use re.findall()
        # regex:
        # 1. Includes a-z, 0-9 and apostrophes: [a-z0-9']
        # 2. Run of all the above chars (present more than once): [a-z0-9']+ 
        # 3. Remove apostrophes from the start or end of the words: strip("'")
        
        words = re.findall(r"[a-z0-9']+", text.lower())
        
        # iterate over the list of valid lower case words:
        for word in words:
            
            # Remove apostrophes from the start or end of the word
            final_word = word.strip("'")                        # strip() will "''" -> ""  : This will be dropped 
            
            # if final_word is None
            if not final_word:                                                      
                continue
            
            # adding a new word to count_dict
            if final_word not in count_dict:
                count_dict[final_word] = 1
                
            # if the word already exists in count_dict:
            else:
                count_dict[final_word] += 1
        
        # to include both (key, value) in the returned list, use dict.items()
        # default sorting: sorts by word (a->z) first and then count in ascending order
        
        # most frequent first; words with the same count are in alphabetical order
        # to sort first on count in descending order and then on words in ascending: 
        # 1. key = (item[1], item[0]) -> indicates sort on count first and then words both in ascending order
        # 2. key = (-item[1], item[0]) -> indicates sort on count first in descending order and on words in ascending
        # 3. To apply this sorting on each tuple use lambda function:
        # 4. Syntax for lambda function -> lambda parameters: expression
        #   1. parameter is item: tuple(word, count)
        #   2. expresssion: (-item[1], item[0])
        
        return sorted(count_dict.items(), key = lambda item: (-item[1], item[0]))
        

    def wordFrequency_dict_get(self, text: str) -> list[tuple[str, int]]:
        self._validate(text)
        """Approach 2: dict.get with a default."""
        
        count_dict = {}
        
        words = re.findall(r"[a-z0-9']+", text.lower())
        
        for word in words:
            # remove leading and trailing apostrophes
            final_word = word.strip("'")
            
            if not final_word:
                continue
            
            count_dict[final_word] = count_dict.get(final_word, 0) + 1
        
        return sorted(count_dict.items(), key = lambda item: (-item[1], item[0]))
            
        
    def wordFrequency_defaultdict(self, text: str) -> list[tuple[str, int]]:
        self._validate(text)
        """Approach 3: defaultdict(int)."""
        
        # int is the factory
        # When you access a missing key, defaultdict calls int(), which gives 0, and stores that under the key
        count_dict = defaultdict(int)
        
        words = re.findall(r"[a-z0-9']+", text.lower())
        
        for word in words:
            final_word = word.strip("'")
            
            if not final_word:
                continue
            
            count_dict[final_word] += 1
        
        return sorted(count_dict.items(), key = lambda item: (-item[1], item[0]))

    def wordFrequency_counter(self, text: str) -> list[tuple[str, int]]:
        self._validate(text)
        """Approach 4: collections.Counter."""
  
        # I need to strip leading and trailing "'" from each word not just from the ends of the entire sentence
        raw_words = re.findall(r"[a-z0-9']+", text.lower())
        
        # strip()
        words = [word.strip("'") for word in raw_words]
        
        # filtering the blank generated after stripping "'"
        words = [word for word in words if word]
        
        # I don't need to iterate over each word in words with Counter()
        # I need to feed an iterator to the Counter()
        count = Counter(words)
        
        # Count() is a dict subclass; it can do everything a dict can do
        # item is just a parameter name I chose in the lambda. It stands for one pair at a time
        return sorted(count.items(), key = lambda item: (-item[1], item[0]))
            

    @staticmethod
    def _validate(text: str) -> None:
        if not isinstance(text, str):
            raise TypeError(f"text must be a string, got {type(text).__name__}")


if __name__ == "__main__":
    s = Solution()
    text = "the cat and the hat. The END!"
    # [("the", 3), ("and", 1), ("cat", 1), ("end", 1), ("hat", 1)]
    # wordFrequency_plain_dict
    print(s.wordFrequency_plain_dict(text))
    
    # wordFrequency_dict_get
    print(s.wordFrequency_dict_get(text))
    
    # wordFrequency_defaultdict
    print(s.wordFrequency_defaultdict(text))
    
    # wordFrequency_counter
    print(s.wordFrequency_counter(text))
