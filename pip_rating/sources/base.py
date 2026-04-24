import datetime
import json
import os
from functools import cached_property
from pathlib import Path

from platformdirs import user_cache_dir


class SourceBase:
    """Base class for all sources"""

    source_name: str
    max_cache_age = datetime.timedelta(days=7)

    def __init__(self, package_name: str):
        self.package_name = package_name

    @property
    def cache_dir(self) -> Path:
        pass

    @property
    def cache_file(self) -> Path:
        pass

    @cached_property
    def is_cache_expired(self) -> bool:
        pass

    def get_from_cache(self) -> dict:
        pass

    def get_cache_data(self) -> dict:
        raise NotImplementedError

    def save_to_cache(self) -> dict:
        pass
