import nltk
nltk.download('universal_tagset')
from nltk.tokenize import word_tokenize

w = word_tokenize('When are you going home?')
print(w)

tagged = nltk.pos_tag(w, tagset='universal')
print(tagged)