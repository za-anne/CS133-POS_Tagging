import csv
import nltk
from nltk.tokenize import word_tokenize

# Download required NLTK packages
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('universal_tagset')

# Open input CSV file and create output CSV file
with open("english-translations - english-translations.csv", "r", encoding="utf-8") as infile, \
     open("pos_tagged_output.csv", "w", newline="", encoding="utf-8") as outfile:

    reader = csv.DictReader(infile)
    
    # Create CSV writer
    writer = csv.writer(outfile)

    # Write column headings hehe
    writer.writerow(["ID", "Sentence", "POS Tags"])

    # Read each row
    for row in reader:

        # Get values from CSV columns
        sentence_id = row["ID"]
        sentence = row["English Translation"]

        # Tokenize sentence
        words = word_tokenize(sentence)

        # Perform POS tagging
        tagged_words = nltk.pos_tag(words, tagset="universal")

        # Store POS tags only
        tags = []

        for word, tag in tagged_words:
            # Remove punctuation
            if word.isalpha():
                tags.append(tag)

        # Combine tags into one string
        pos_tags = " ".join(tags)

        # Write results to output CSV
        writer.writerow([sentence_id, sentence, pos_tags])

print("~Finished POS tagging~")
print("Results saved as pos_tagged_output.csv")