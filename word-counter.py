import pandas as pd
from collections import Counter
import re

lexicon = pd.read_csv("kankanaey-lexicon.csv")

file = pd.read_csv("kankanaey-sentences.csv")
counter = Counter()

lexicon_dict = dict(zip(lexicon["Word"].str.lower(), lexicon["POS"]))

for sentence in file ["Kankanaey Sentence"]:
    words = re.findall(r"\b[\w-]+\b", sentence.lower())
    counter.update(words)

unique_words = sorted(counter.keys())

results = []

for word in unique_words:
   if word in lexicon_dict:
       results.append({
              "Word": word,
              "Frequency": counter[word],
              "POS": lexicon_dict[word],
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
