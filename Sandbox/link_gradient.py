#!/usr/bin/env python

import pandas as pd
import yaml
import os

from pylindas.pyshareddimension import SharedDimension
from pylindas.lindas.upload import upload_ttl
from pylindas.lindas.query import cube_exists

BASEDIR = os.path.dirname(__file__)
CONFIGFILE = os.path.join(BASEDIR, "gradint_description.yml")
SDFILE = os.path.join(BASEDIR, "sd_gradint.ttl")
SHACLFILE = os.path.join(BASEDIR, "sd_gradInt_Shacl_result.ttl")
SHAREDDIMENSIONSHAPE = "https://raw.githubusercontent.com/Kronmar-Bafu/lindas-pylindas/refs/heads/main/pylindas/pyshareddimension/shared_dimension_shape.ttl"
GRADIENTFILE = os.path.join(BASEDIR, "../data/gradient.csv")
INTENSITYFILE = os.path.join(BASEDIR, "../data/nais_intensity_levels.csv")
LINKFILE = os.path.join(BASEDIR, "../data/link_nais_gradient.csv")

link_table = pd.read_csv(LINKFILE, encoding="utf8", sep=",")
intensity = pd.read_csv(INTENSITYFILE, encoding="utf8", sep=",")
grad = pd.read_csv(GRADIENTFILE, encoding="utf8", sep=",")

#terms_df = pd.merge(grad, intensity, how="cross")

with open(CONFIGFILE) as file:
    sd_yaml = yaml.safe_load(file)

sd = SharedDimension(dataframe=terms_df, sd_yaml=sd_yaml, environment="TEST", local=True)
sd.prepare_data()
sd.write_sd()
sd.write_terms()
sd.serialize(SDFILE)
print(sd)



with open(CONFIGFILE) as file:
    sd_yaml = yaml.safe_load(file)
