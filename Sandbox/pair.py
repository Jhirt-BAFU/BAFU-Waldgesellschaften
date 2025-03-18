import csv
import pprint

input_file = csv.DictReader(open("data/nais.csv", encoding="utf8"))
for row in input_file:
    pprint.pprint(row)

