import pandas as pd
import os
from SPARQLWrapper import SPARQLWrapper, JSON
import json

def lookup_gemeinde_identifiers(gemeinden: str) -> None:
    mapping = dict()
    for gemeinde in gemeinden:
        query = f"select ?identifier {{?uri <http://schema.org/name> \"{gemeinde}\"; a <https://schema.ld.admin.ch/Municipality> ; <http://schema.org/identifier> ?identifier}}"
        sparql = SPARQLWrapper("https://lindas.admin.ch/query")
        sparql.setQuery(query)
        sparql.setReturnFormat(JSON)
        results = sparql.query().convert()
        if "results" in results and "bindings" in results["results"]:
            value = results["results"]["bindings"][0]["identifier"]["value"]
            print(f"{gemeinde}: {value}")
            mapping[gemeinde] = value
        else:
            print("No results found.")

    with open("gemeinde_mappings.json", "w", encoding="utf-8") as file:
        json.dump(mapping, file, ensure_ascii=False, indent=4)


def main():
    dataframe = pd.read_csv("./soil_limits/Bodenbelastung durch Schwermetalle-full.csv", sep=",")

    if os.path.exists("./gemeinde_mappings.json"):
        pass
    else:
        lookup_gemeinde_identifiers(dataframe["Gemeinde"].unique())

    with open("gemeinde_mappings.json","r", encoding="utf-8") as file:
        gemeinde_mapping = json.load(file)
    dataframe["Gemeinde-nr"] = dataframe["Gemeinde"].map(gemeinde_mapping)

    dataframe = dataframe[["Gemeinde-nr","Schwermetall","Schwermetallkonzentration (mg/kg DM)","Beprobungszeitraum"]]

    # due to time constraints, I'll kick out some data
    dataframe = dataframe[dataframe['Schwermetallkonzentration (mg/kg DM)'] != '-']
    dataframe = dataframe[dataframe['Beprobungszeitraum'] != '2015-2019']
    dataframe.to_csv("./soil_limits/data.csv", sep=",", index=False)

if __name__ == "__main__":
    main()