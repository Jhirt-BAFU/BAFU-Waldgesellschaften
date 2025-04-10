import os

import pandas as pd
import yaml
from pylindas import Cube
from pylindas.lindas import upload, query


def check_and_upload(cube_uri: str, dir_path: str, environment: str, graph: str) -> None:
    exists = query.cube_exists(cube_uri=cube_uri, environment=environment)

    if exists:
        print(f"Cube <{cube_uri}> is up")
    else:
        print(f"Cube <{cube_uri}> is not up! Preparing upload...")
        data = pd.read_csv(dir_path + "/data.csv", encoding='utf-8', sep=",")
        with open(dir_path + "/description.yaml", encoding="utf-8") as file:
            description = yaml.safe_load(file)

        cube = Cube(dataframe=data, cube_yaml=description, environment=environment, local=True)
        cube.prepare_data().write_cube().write_observations().write_shape()

        valid, text = cube.validate()
        if valid:
            cube.serialize(dir_path + "/cube.ttl")
            upload.upload_ttl(
                filename=dir_path + "/cube.ttl", db_file="lindas.ini",
                environment=environment, graph_uri=graph
            )
        else:
            print(f"No upload for <{cube_uri}> happened. Cube was not valid:\n{text}")


def main(environment: str, graph: str):
    cube_uris = ["https://environment.ld.admin.ch/foen/test_target/cube/target_1/1",
                 "https://communication.ld.admin.ch/ofcom/test_target/cube/target_ofcom/1",
                 "https://environment.ld.admin.ch/foen/test_target/cube/target_mfm_u/1",
                 "https://environment.ld.admin.ch/foen/test_target/cube/target_soil/1",
                 "https://environment.ld.admin.ch/foen/test_target/cube/target_future/1"]
    cube_dirs = ["./co2_limits",
                 "./ofcom_limits",
                 "./mfm-u_limits",
                 "./soil_limits",
                 "./co2_future"]

    for cb_r, cb_dr in zip(cube_uris, cube_dirs):
        check_and_upload(cb_r, cb_dr, environment, graph)

if __name__ == "__main__":
    environment = os.getenv("CI_ENVIRONMENT_NAME")
    graph = os.getenv("GRAPH")
    print(environment)
    main(environment, graph)