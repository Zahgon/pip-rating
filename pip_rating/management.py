# -*- coding: utf-8 -*-
"""Console script for pip-rating."""
import os
import platform
import sys
import warnings
from pathlib import Path
from typing import Optional, List

import click
import requests
from requests import RequestException
from rich.console import Console

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    from pkg_resources import parse_version

import pip_rating
from pip_rating import project_name, __version__
from pip_rating._compat import USER_CACHE_DIR
from pip_rating.dependencies import Dependencies
from pip_rating.exceptions import catch
from pip_rating.req_files import get_req_file_cls, REQ_FILE_CLASSES, find_in_directory
from pip_rating.req_files.package_list import PackageList
from pip_rating.results import Results, FORMATS


def is_last_version() -> Optional[bool]:
    pass


@click.group(invoke_without_command=True)
@click.option("--version", "-v", is_flag=True, help="Show version and exit.")
@click.pass_context
def cli(ctx: click.Context, version: bool):
    """Are the dependencies (and their dependencies) of your project secure and maintained?
    Running this command without arguments detects the dependencies file of your project
    (it supports *requirements.in, requirements.txt, setup.py, setup.cfg, Pipenv and pyproject.toml*)
    and analyzes it.

    If your file is not detected (or you want to parse another file, like your development dependencies)
    you can use the ``analyze-file`` command.
    """
    pass


def common_options(function):
    pass


@cli.command()
@click.argument("file", type=click.Path(exists=True, dir_okay=False))
@click.option(
    "--file-type", type=click.Choice(list(REQ_FILE_CLASSES.keys())), default=None
)
@common_options
def analyze_file(
    file: str,
    file_type: Optional[str],
    cache_dir: str,
    index_url: str,
    extra_index_url: str,
    format_name: str,
    to_file: Optional[str],
    ignore_packages: List[str],
):
    """Analyze a requirements file. A requirements file is required as argument. By default, it tries to detect the
    type of the file, but you can force it using the ``--file-type`` option. The supported file types are:
    *requirements.txt, requirements.in, setup.py, setup.cfg, Pipfile and pyproject.toml*.
    """
    pass


@cli.command()
@click.argument("package_names", nargs=-1, required=True)
@common_options
def analyze_package(
    package_names: List[str],
    cache_dir: str,
    index_url: str,
    extra_index_url: str,
    format_name: str,
    to_file: str,
    ignore_packages: List[str],
):
    """Analyze a package. A package name is required as argument. The syntax is the same as pip install. For example:
    ``Django==4.2.3``. If only one package is specified, it will show their dependencies in detail.
    """
    pass


def manage():
    """Entry point for the console script."""
    catch(cli)()


if __name__ == "__main__":
    manage()
