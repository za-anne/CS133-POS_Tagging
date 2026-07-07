# KANKANAEY ARRAY-BASED POS TAGGER


# POS Wordsssssssss tag thingy

V = [
    "mangan", "umay", "umali", "mapan", "agadal", "agtrabaho", "agbasa", "agsurat", "aguray",
    "agannad", "ay-ayaten", "sumaa-am", "laydem", "am-amagen"
]


PRO = [
    "ak", "ka", "taka", "kami", "kayo", "da", "mo", "na"
]

PRE = [
    "ed",
]


ADJ = [
    "nasayaat", "naimas", "napintas", "nabisin", "nabannog", "nalasat", "naliday", "wani"
]

ADV = [

]


N = [
    "balay", "eskwelaan", "ina", "ama", "danum", "ubing", "beey"
]

Q = [
    "pig-an", "intoy", "sinoy"
]


particles = [
    "ta", "ngarud"
]


NE = [
    "saan", "awan"
]


IN = [
    "kumusta", "ay"
]


# ============================================
# POS Tagging Function
# ============================================

def pos_tag(sentence):

    words = sentence.lower().split()

    tagged_words = []


    for word in words:

        if word in V:
            tag = "VERB"

        elif word in PRO:
            tag = "PRONOUN"

        elif word in PRE:
            tag = "PREPOSITION"

        elif word in ADJ:
            tag = "ADJECTIVE"

        elif word in ADV:
            tag = "ADVERB"

        elif word in N:
            tag = "NOUN"

        elif word in Q:
            tag = "QUESTION WORD"

        elif word in particles:
            tag = "PARTICLE"

        elif word in NE:
            tag = "NEGATION"

        elif word in IN:
            tag = "INTERJECTION"

        # Rules for unknown words???
        elif word.startswith("ag"):
            tag = "VERB"

        elif word.startswith("na"):
            tag = "ADJECTIVE"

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