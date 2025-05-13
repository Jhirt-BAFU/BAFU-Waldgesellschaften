#!/usr/bin/env python

import pandas as pd
import yaml
import os

from pylindas.pyshareddimension import SharedDimension
from pylindas.lindas.upload import upload_ttl
from pylindas.lindas.query import cube_exists

BASEDIR = os.path.dirname(__file__)
DIMENSIONFILE = os.path.join(BASEDIR, "../data/nais.csv")
CONFIGFILE = os.path.join(BASEDIR, "nais.yml")
SDFILE = os.path.join(BASEDIR, "../ttl/nais.ttl")
SHAREDDIMENSIONSHAPE = "https://raw.githubusercontent.com/Kronmar-Bafu/lindas-pylindas/refs/heads/main/pylindas/pyshareddimension/shared_dimension_shape.ttl"

LINK1 = os.path.join(BASEDIR, "../data/link_nais_altitude.csv")
LINK2 = os.path.join(BASEDIR, "../data/link_nais_exposition.csv")
LINK3 = os.path.join(BASEDIR, "../data/link_nais_gradient.csv")
LINK4 = os.path.join(BASEDIR, "../data/link_nais_plant.csv")
BASE1 = os.path.join(BASEDIR, "../data/altitude.csv")
BASE2 = os.path.join(BASEDIR, "../data/exposition.csv")
BASE3 = os.path.join(BASEDIR, "../data/gradient.csv")

terms_df = pd.read_csv(DIMENSIONFILE, encoding="utf8", sep=",")
alt = pd.read_csv(LINK1, encoding="utf8", sep=",")
exp = pd.read_csv(LINK2, encoding="utf8", sep=",")
grad = pd.read_csv(LINK3, encoding="utf8", sep=",")
plant = pd.read_csv(LINK4, encoding="utf8", sep=",")
altbase = pd.read_csv(BASE1, encoding="utf8", sep=",")
expbase = pd.read_csv(BASE2, encoding="utf8", sep=",")
gradbase = pd.read_csv(BASE3, encoding="utf8", sep=",")

alt = alt[alt["NAIS_INTENSITY_LEVEL"] != 0].rename(columns={"NAIS_INTENSITY_LEVEL": "NAIS_INTENSITY_ALT"}).merge(altbase, how="left", on="ALTITUDE_ID")
exp = exp[exp["NAIS_INTENSITY_LEVEL"] != 0].rename(columns={"NAIS_INTENSITY_LEVEL": "NAIS_INTENSITY_EXP"}).merge(expbase, how="left", on="EXPOSITION_ID")
grad = grad[grad["NAIS_INTENSITY"] != 0].rename(columns={"NAIS_INTENSITY": "NAIS_INTENSITY_GRAD"}).merge(gradbase, how="left", on="GRADIENT_ID")
plant = plant.rename(columns={"INTENSITY_ID": "NAIS_INTENSITY_PLANT"})

terms_df = pd.merge(terms_df, alt, how = "left", on="NAIS_ID")
terms_df = pd.merge(terms_df, exp, how = "left", on="NAIS_ID")
terms_df = pd.merge(terms_df, grad, how = "left", on="NAIS_ID")
terms_df = pd.merge(terms_df, plant, how = "left", on="NAIS_ID")

terms_df["ALT"] =""
terms_df["EXP"]=""
terms_df["GRAD"]=""
terms_df["PLANT"]=""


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
