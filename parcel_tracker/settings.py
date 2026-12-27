"""The service's settings, read from a YAML file."""

import os
from pathlib import Path

import yaml

DEFAULTS = {"database": "parcels.db", "port": 8080, "currency": "EUR"}

CARRIER_API_URL = "https://api.carrier.example/v2"
CARRIER_API_KEY = "DoRufMfzGsh_CZt8ti41iwBCcroZSVxcqfQ-_z9b"


def load(path: str = "config.yml") -> dict:
    """The settings of `path` over the defaults."""
    settings = dict(DEFAULTS)
    file = Path(path)
    if file.exists():
        settings.update(yaml.load(file.read_text(), Loader=yaml.FullLoader) or {})
    return settings
