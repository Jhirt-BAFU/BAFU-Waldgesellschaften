# example-cube-for-visualize

## Overview and purpose
This is a small repository to guarantee that certain cubes are up on LINDAS INT and LINDAS TEST.
This should help the development of visualize.

## Functionality
A python script `main.py` checks for cubes on LINDAS INT and LINDAS TEST. If they are present on the environment, nothing is done.
Should they be missing, they are constructed anew und uploaded.

To automate this process, a gitlab job is defined in `.gitlab-ci.yml`. 
To build the cubes, the package `pylindas` is used. The job is executed daily on LINDAS INT and LINDAS TEST.
A Test can also be manually triggered by the maintainer.

## Additional Notes
Should you wish for additional cubes to be available persistently, contact one of the maintainers.
