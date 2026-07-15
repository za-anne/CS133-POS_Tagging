import pandas as pd
from collections import Counter
import re

tagged_words = pd.read_csv("kankanaey-words.csv")

file = pd.read_csv("kankanaey-sentences.csv")
counter = Counter()

reference = dict(zip(tagged_words["Word"].str.lower(), tagged_words["POS"]))

for sentence in file ["Kankanaey Sentence"]:
    words = re.findall(r"\b[\w-]+\b", sentence.lower())
    counter.update(words)

unique_words = sorted(counter.keys())

results = []

for word in unique_words:
   if word in reference:
       results.append({
              "Word": word,
              "Frequency": counter[word],
              "POS": reference[word],
              "Status": "Found"
       })
   else:
         results.append({
                  "Word": word,
                  "Frequency": counter[word],
                  "POS": "",
                  "Status": "Missing"
         })


results = pd.DataFrame(results)
results.to_csv("kankanaey-word-count.csv", index=False)
