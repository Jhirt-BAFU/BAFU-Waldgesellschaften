import os

import runpy
from pathlib import Path
import pandas as pd
import yaml
from pylindas import Cube
from pylindas.lindas import upload, query

import requests
import stardog
from configparser import ConfigParser
from typing import Union



#URL = "https://stardog-test.cluster.ldbar.ch/lindas?graph=..."
#HEADERS = {'Content-Type': 'text/turtle', 'Authorization': }

# def uplod_ttl(filename: str, named_graph: str, password: str):
#     with open(filename) as file:
#         graph = file.read()
#         response = requests.request("POST", )


def _load_config(db_file:str, environment: str) -> dict:
    parser = ConfigParser()
    parser.read(db_file)
    
    config = {}
    if parser.has_section(environment):
        params = parser.items(environment)
        for param in params:
            config[param[0]] = param[1]
    else:
        raise Exception(f"Environment '{environment}' not found in db_file")

    return config

def upload_ttl(filename: Union[str,list], db_file: str, environment: str, graph_uri: str, clear_graph: bool = False):
    conn_details = _load_config(db_file, environment)

    # todo: could graph_uri be specified in lindas.ini?
    with stardog.Connection("lindas", **conn_details) as conn:
        conn.begin()
        if clear_graph and graph_uri:
            #if graph_URI is Null or not given as an arugment, conn.clear clears the whole database, we are not risking that.
            conn.clear(graph_uri=graph_uri)
        if isinstance(filename, str):
            conn.add(stardog.content.File(file=filename), graph_uri=graph_uri)
        else:
            for f in filename:
                print(f"Uploading {str(f)} ...")
                conn.add(stardog.content.File(file=str(f)), graph_uri=graph_uri)
        conn.commit()

# TODO: remove live patch for upload function - once upstream PR is merged
upload.upload_ttl = upload_ttl

def uploadt(environment: str, graph: str) -> None:
    paths = Path("ttl").glob("*.ttl")
    abs_paths = [str(f.resolve()) for f in paths]
    print('type abspath')
    print(type(abs_paths))
    print('type abspath[0]')
    print(type(abs_paths[0]))
    upload.upload_ttl(filename = abs_paths, db_file="lindas.ini",environment=environment, graph_uri=graph, clear_graph=True)

def main(environment: str, graph: str):
    for program in Path("generators").glob("*.py"):
        print(f"Running {program.name}")
        runpy.run_path(str(program), run_name="__main__")
    uploadt(environment, graph)

if __name__ == "__main__":
    environment = os.getenv("CI_ENVIRONMENT_NAME")
    graph = os.getenv("GRAPH")
    print(environment)
    print(graph)
    main(environment, graph)