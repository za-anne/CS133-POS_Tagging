

# KANKANAEY ARRAY-BASED POS TAGGER


# POS Wordsssssssss tag thingy

verb = [
    "mangan", "umay", "umali", "mapan", "agadal", "agtrabaho", "agbasa", "agsurat", "aguray",
    "agannad", "ay-ayaten", "sumaa-am", "laydem", "am-amagen"
]


pronoun = [
    "ak", "ka", "taka", "kami", "kayo", "da", "mo", "na"
]

preposition = [
    "ed",
]


adjective = [
    "nasayaat", "naimas", "napintas", "nabisin", "nabannog", "nalasat", "naliday", "wani"
]

adverb = [

]


noun = [
    "balay", "eskwelaan", "ina", "ama", "danum", "ubing", "beey"
]

question = [
    "pig-an", "intoy", "sinoy"
]


particle = [
    "ta", "ngarud"
]


negation = [
    "saan", "awan"
]


interjection = [
    "kumusta", "ay"
]

# determiner

# ============================================
# POS Tagging Function
# ============================================

def pos_tag(sentence):

    words = sentence.lower().split()

    tagged_words = []


    for word in words:

        if word in verb:
            tag = "V"

        elif word in pronoun:
            tag = "PRO"

        elif word in preposition:
            tag = "PRE"

        elif word in adjective:
            tag = "ADJ"

        elif word in adverb:
            tag = "ADV"

        elif word in noun:
            tag = "N"

        elif word in question:
            tag = "Q"

        elif word in particle:
            tag = "PAR"

        elif word in negation:
            tag = "NE"

        elif word in interjection:
            tag = "IN"

        # Rules for unknown words???
        elif word.startswith("ag"):
            tag = "V"

        elif word.startswith("na"):
            tag = "ADJ"

        else:
            tag = "UNKNOWN"


        tagged_words.append([word, tag])


    return tagged_words


# Main Programmmm aohfkashfkasbdfkasbf


print(" KANKANAEY POS TAGGER")
print(" ~~~~~~~~~~~~~~~~~~~~~")


sentence = input("Enter Kankanaey sentence: ")


result = pos_tag(sentence)


print("\nWord\t\tPOS Tag")
print("----------------------------")


for item in result:
    print(item[0], "\t\t", item[1])