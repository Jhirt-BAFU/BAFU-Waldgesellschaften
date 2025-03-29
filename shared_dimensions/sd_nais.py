#!/usr/bin/env python

import pandas as pd
import yaml
import os

from pylindas.pyshareddimension import SharedDimension
from pylindas.lindas.upload import upload_ttl
from pylindas.lindas.query import cube_exists

BASEDIR = os.path.dirname(__file__)
DIMENSIONFILE = os.path.join(BASEDIR, "../data/nais.csv")
CONFIGFILE = os.path.join(BASEDIR, "nais_description.yml")
SDFILE = os.path.join(BASEDIR, "sd_nais.ttl")
SHACLFILE = os.path.join(BASEDIR, "sd_nais_Shacl_result.ttl")
SHAREDDIMENSIONSHAPE = "https://raw.githubusercontent.com/Kronmar-Bafu/lindas-pylindas/refs/heads/main/pylindas/pyshareddimension/shared_dimension_shape.ttl"
LINKFILE = os.path.join(BASEDIR, "../data/link_nais_gradient.csv")

nais = pd.read_csv(DIMENSIONFILE, encoding="utf8", sep=",")
link = pd.read_csv(LINKFILE, encoding="utf8", sep=",")

terms_df = pd.merge(nais, link, how="inner", on=["NAIS_ID", "NAIS_ID"])
print(terms_df)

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
resultBool, resultTxt = sd.validate(SHAREDDIMENSIONSHAPE, SHACLFILE)
print(f"Shared dimension validation result: {resultBool}, with message '{resultTxt}'")
