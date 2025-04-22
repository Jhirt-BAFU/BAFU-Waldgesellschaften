#!/usr/bin/env python

import pandas as pd
import yaml
import os

from pylindas.pyshareddimension import SharedDimension
from pylindas.lindas.upload import upload_ttl
from pylindas.lindas.query import cube_exists

BASEDIR = os.path.dirname(__file__)
DIMENSIONFILE = os.path.join(BASEDIR, "../data/plant.csv")
CONFIGFILE = os.path.join(BASEDIR, "plant.yml")
SDFILE = os.path.join(BASEDIR, "../ttl/plant.ttl")
SHAREDDIMENSIONSHAPE = "https://raw.githubusercontent.com/Kronmar-Bafu/lindas-pylindas/refs/heads/main/pylindas/pyshareddimension/shared_dimension_shape.ttl"

LINK1 = os.path.join(BASEDIR, "../data/plant_categories.csv")

category = pd.read_csv(LINK1, encoding="utf8", sep=",")
plant = pd.read_csv(DIMENSIONFILE, encoding="utf8", sep=",")

terms_df = pd.merge(plant, category, how = "left", on="CATEGORY_ID")
terms_df['CATEGORY_ID'] = terms_df['CATEGORY_ID'].fillna(0).astype(int)


with open(CONFIGFILE) as file:
    sd_yaml = yaml.safe_load(file)

sd = SharedDimension(dataframe=terms_df, sd_yaml=sd_yaml, environment="TEST", local=True)
sd.prepare_data()
sd.write_sd()
sd.write_terms()
sd.serialize(SDFILE)
print(sd)

# About the SHACL validation, please see the comment of the SharedDimension.validate() method
#   in order to understand the parameters
# This is work in progress as the SHACL file has to be passed as parameter instead of being downloaded from the Web behind the scene
resultBool, resultTxt = sd.validate(SHAREDDIMENSIONSHAPE)
print(f"Shared dimension validation result: {resultBool}, with message '{resultTxt}'")
