"""
Make sure to run the following first:
```bash
python -m wn download "oewn:2025+"
```
"""

from tqdm import tqdm

from itertools import chain, combinations

import wn
from collections import Counter

words = wn.words()
bags = {word: Counter(word.lemma()) for word in tqdm(words, desc="Calculating bags")}

with open("sense-results.txt", "w") as f:
    for word1, word2 in tqdm(
        combinations(words, 2), total=len(words) * (len(words) - 1) // 2
    ):
        anagram = bags[word1] == bags[word2]
        if not anagram:
            continue
        senses_in_common = set(word1.senses()) & set(word2.senses())
        if senses_in_common:
            print(word1, word2, senses_in_common)
            print(word1, word2, senses_in_common, file=f, flush=True)
