"""Setup Script for DBUtilsX"""

import warnings
import os
import shutil
from sys import version_info

from setuptools import setup


py_version = version_info[:2]
if not (3, 8) <= py_version < (4, 0):
    raise ImportError("Python %d.%d is not supported by DBUtils." % py_version)

warnings.filterwarnings("ignore", "Unknown distribution option")

__version__ = "2.0.0"

readme = open("README.md").read()

setup(
    name="RDSDriver",
    version=__version__,
    description="RDS DB API 2.0 driver with DBUtils support",
    project_urls={
        "Source Code": "https://devops.aishu.cn/AISHUDevOps/ONE-Architecture/_git/proton-rds-sdk-py"
    },
    platforms=["x86_64", "aarch64"],
    license="MIT License",
    packages=[
        "dbutilsx",
        "dbutilsx.dbutils",
        "rdsdriver",
        "rdsdriver.dm",
        "rdsdriver.mysql",
        "rdsdriver.kingbase",
    ],
    python_requires=">=3.8, <4",
    zip_safe=False,
    install_requires=[
        "pymysql[rsa]==1.1.2",
        "dmPython==2.5.26",
        "ksycopg2==2.9.0",
    ],
)

if os.path.exists("./build"):
    shutil.rmtree("./build")
if os.path.exists("./RDSDriver.egg-info"):
    shutil.rmtree("./RDSDriver.egg-info")
