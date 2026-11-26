"""Typed environment configuration powered by pydantic-settings."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[2]


class EnvSettings(BaseSettings):
    """Validated runtime environment variables loaded from `.env`."""

    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    port: int = Field(default=5000, alias="PORT", ge=1, le=65535)
    solara_host: str = Field(default="0.0.0.0", alias="SOLARA_HOST")
    app_env: Literal["development", "staging", "production"] = Field(
        default="development",
        alias="APP_ENV",
    )
    app_url: str = Field(default="http://localhost:5000", alias="APP_URL")
    api_base_url: str = Field(default="http://localhost:8000/api", alias="API_BASE_URL")


@lru_cache(maxsize=1)
def get_env() -> EnvSettings:
    """Return cached application environment settings."""
    return EnvSettings()


env = get_env()
