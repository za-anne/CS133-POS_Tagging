import pandas as pd
words = pd.read_csv("kankanaey-words.csv")
sentences = pd.read_csv("kankanaey-sentences.csv")

word_tags ={}
for _, row in words.iterrows():
    if pd.isna(row["Word"]):
        continue
    word_tags[row["Word"].lower()] = row["POS"]


def tag_sentence(sentence):
    tokens = sentence.replace(".","").replace(",","").replace("!","").replace("?","").split()
    tagged = []
    for token in tokens:
        tag = word_tags.get(token.lower(), "X")
        tagged.append(tag)
    return " ".join(tagged)

sentences["pos-tagged"] = sentences["Kankanaey Sentence"].apply(tag_sentence)
sentences.to_csv("kankanaey-pos-tags.csv", index=False)