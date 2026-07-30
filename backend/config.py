"""Application configuration."""
import os
from functools import lru_cache
from pathlib import Path
from dotenv import dotenv_values, load_dotenv
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolve the file beside this module so this works with `uvicorn backend.app:app`
# from any working directory, while preserving an explicitly supplied environment key.
ENV_FILE = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=ENV_FILE, override=False)


def _first_non_empty(*values: str | None) -> str | None:
    """Return the first configured value that is not empty or whitespace."""
    for value in values:
        if value and value.strip():
            return value.strip()
    return None

# Keep the provider credential in the local backend/.env file only. The Gemma
# client converts a missing value into a clear service configuration error.
# Parse backend/.env directly as a fallback. This prevents a blank inherited
# GEMMA_API_KEY environment variable from masking the populated local file.
API_KEY = _first_non_empty(
    os.getenv("GEMMA_API_KEY"),
    dotenv_values(ENV_FILE).get("GEMMA_API_KEY"),
)

class Settings(BaseSettings):
    """Runtime settings."""
    gemma_api_key: str | None = Field(default=API_KEY, alias="GEMMA_API_KEY")
    gemma_model: str = Field(default="models/gemma-4-31b-it", alias="GEMMA_MODEL")
    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")

    @field_validator("gemma_api_key", mode="before")
    @classmethod
    def fall_back_to_dotenv_key(cls, value: str | None) -> str | None:
        """Use the backend/.env key when an inherited value is blank."""
        return _first_non_empty(value, API_KEY)

@lru_cache
def get_settings() -> Settings:
    """Return cached settings."""
    return Settings()


