"""
import nltk
nltk.download('cmudict')
"""

from itertools import combinations

from collections import Counter

from nltk.corpus import cmudict
from tqdm import tqdm

entries = cmudict.entries()
bags = {word: Counter(word) for word, _ in tqdm(entries, desc="Calculating bags")}
with open("pronun-results.txt", "w") as f:
    for (word1, pronun1), (word2, pronun2) in tqdm(
        combinations(entries, 2), total=len(entries) * (len(entries) - 1) // 2
    ):
        anagram = bags[word1] == bags[word2]
        if not anagram:
            continue
        same_pronunciation = pronun1 == pronun2
        if same_pronunciation:
            print(word1, word2, pronun1)
            print(word1, word2, pronun1, file=f, flush=True)
