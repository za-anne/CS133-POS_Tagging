import nltk
with open("grammar.cfg", "r") as file:
    grammar = nltk.CFG.fromstring(file.read())

from nltk.parse import ChartParser
parser = ChartParser(grammar)
 
import csv
with open("test-cfg.csv", newline='', encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    for row in reader:
        tokens = row["Tags"].split()
        trees = list(parser.parse(tokens))
        if trees:
            print(row["ID"], "\033[32m Parsed Successfully \033[0m")
            print(trees[0])
        else:
            print(row["ID"],"\033[31mCannot be Parsed \033[0m")

