import pandas as pd
lexicon = pd.read_csv("kankanaey-lexicon.csv")
corpus = pd.read_csv("additional-kne.csv")

word_tags ={}
for _, row in lexicon.iterrows():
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

corpus["pos-tagged"] = corpus["Kankanaey Sentence"].apply(tag_sentence)
corpus.to_csv("additional-kne-pos.csv", index=False)