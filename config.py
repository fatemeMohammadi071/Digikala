"""Where the product assistant finds its model service: address, key and model name."""

from __future__ import annotations

import os
from dataclasses import dataclass


class ConfigError(Exception):
    """A required environment variable is missing or empty."""


@dataclass
class Config:
    base_url: str
    api_key: str
    model: str


def load_config() -> Config:
    base_url=os.environ.get("LLM_BASE_URL", "").strip()
    api_key=os.environ.get("LLM_API_KEY", "").strip()
    model=os.environ.get("LLM_MODEL", "").strip()

    if not base_url:
        raise ConfigError("LLM_BASE_URL is missing or empty")
    if not api_key:
        raise ConfigError("LLM_API_KEY is missing or empty")
    if not model:
        raise ConfigError("LLM_MODEL is missing or empty")

    return Config(
        base_url=base_url,
        api_key=api_key,
        model=model
    )
