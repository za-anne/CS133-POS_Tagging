import pandas as pd
lexicon = pd.read_csv("kankanaey-lexicon.csv")

word_tags ={}
for _, row in lexicon.iterrows():
    if pd.isna(row["Word"]):
        continue
    word = str(row["Word"]).lower().strip()
    pos = str(row["POS"]).strip()

    word_tags[word] = pos

sentence = "Ibagam mo intoy banag din kali na."
tokens = sentence.replace("?", "").replace("!", "").replace(".", "").split()

tagged =[]
for token in tokens:
    token_lower = token.lower()
    if token_lower in word_tags:
        tagged.append((token, word_tags[token_lower]))
    else:
        tagged.append((token, "UNK"))

print(tagged)
