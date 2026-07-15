import csv
import nltk
from nltk.tokenize import word_tokenize

with open("english-translations.csv", "r", encoding="utf-8-sig") as infile, \
     open("english-pos-tags.csv", "w", newline="", encoding="utf-8") as outfile:

    reader = csv.DictReader(infile)
    
    writer = csv.writer(outfile)

    writer.writerow(["ID", "Sentence", "POS Tags"])

    for row in reader:

        sentence_id = row["ID"]
        sentence = row["English Translation"]

        words = word_tokenize(sentence)

        tagged_words = nltk.pos_tag(words, tagset="universal")

        tags = []

        for word, tag in tagged_words:
            if word.isalpha():
                tags.append(tag)

        pos_tags = " ".join(tags)

        writer.writerow([sentence_id, sentence, pos_tags])

print("~Finished POS tagging~")
print("Results saved as english-pos-tags.csv")