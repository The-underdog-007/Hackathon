"""Application configuration."""
import os
from functools import lru_cache
from pathlib import Path
from dotenv import load_dotenv
from pydantic import Field, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolve the file beside this module so this works with `uvicorn backend.app:app`
# when the server is started from the project root.
load_dotenv(Path(__file__).with_name(".env"))

# Keep the provider credential in the local backend/.env file only. The Gemma
# client converts a missing value into a clear service configuration error.
API_KEY = os.getenv("GEMMA_API_KEY")

class Settings(BaseSettings):
    """Runtime settings."""
    gemma_api_key: str | None = Field(default=API_KEY, alias="GEMMA_API_KEY")
    gemma_api_url: HttpUrl | None = Field(default=None, alias="GEMMA_API_URL")
    gemma_model: str = Field(default="gemma-3-27b-it", alias="GEMMA_MODEL")
    gemma_timeout_seconds: float = Field(default=45.0, alias="GEMMA_TIMEOUT_SECONDS")
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

@lru_cache
def get_settings() -> Settings:
    """Return cached settings."""
    return Settings()
