import os
from glob import glob
import runpy
from pathlib import Path
import pandas as pd
import yaml
from pylindas import Cube
from pylindas.lindas import upload, query

def uploadt(environment: str, graph: str) -> None:
    print("Starting upload...")
    paths = Path("ttl").glob("*.ttl")
    abs_paths = [str(f.resolve()) for f in paths]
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