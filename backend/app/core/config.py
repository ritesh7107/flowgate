"""Environment-backed application configuration using pydantic-settings."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed settings automatically loaded from environment variables or `.env`."""

    app_name: str = "FlowGate AI Gateway"
    app_version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"
    database_url: str = "sqlite:///./flowgate.db"
    debug: bool = False
    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    # Optional external free-tier AI providers (empty = use built-in simulators)
    gemini_api_key: str = ""
    ollama_base_url: str = "http://localhost:11434"
    openai_compat_base_url: str = ""
    openai_compat_api_key: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings singleton so `.env` is only read once."""
    return Settings()
