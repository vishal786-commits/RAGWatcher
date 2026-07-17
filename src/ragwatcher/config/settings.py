"""Centralised application settings.

All configuration is sourced from environment variables (prefixed
``RAGWATCHER_``) or an ``.env`` file. There are **no hardcoded values** elsewhere
in the codebase — every tunable flows through :class:`Settings`.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

Environment = Literal["development", "staging", "production"]
LogFormat = Literal["console", "json"]
LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


class Settings(BaseSettings):
    """Strongly-typed application settings loaded from the environment."""

    model_config = SettingsConfigDict(
        env_prefix="RAGWATCHER_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # --- Application -----------------------------------------------------
    app_name: str = "RAGWatcher"
    environment: Environment = "development"
    debug: bool = True
    host: str = "0.0.0.0"
    port: int = 8000

    # --- Logging ---------------------------------------------------------
    log_level: LogLevel = "INFO"
    log_format: LogFormat = "console"

    # --- Database --------------------------------------------------------
    # SQLite by default; a Postgres URL can be dropped in with no code changes.
    database_url: str = "sqlite:///./ragwatcher.db"

    # --- Document corpus -------------------------------------------------
    dataset_dir: str = "./dataset"

    # --- OpenAI ----------------------------------------------------------
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_embedding_model: str = "text-embedding-3-small"

    # --- Pinecone --------------------------------------------------------
    pinecone_api_key: str = ""
    pinecone_index: str = "ragwatcher"
    pinecone_cloud: str = "aws"
    pinecone_region: str = "us-east-1"
    pinecone_metric: str = "cosine"

    # --- Retrieval / chunking defaults -----------------------------------
    chunk_size: int = Field(default=1000, ge=1)
    chunk_overlap: int = Field(default=150, ge=0)
    top_k: int = Field(default=5, ge=1)
    rerank_top_n: int = Field(default=3, ge=1)

    # --- Prompt ----------------------------------------------------------
    prompt_version: str = "v1"

    @property
    def is_production(self) -> bool:
        """Whether the app is running in a production environment."""
        return self.environment == "production"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a process-wide cached :class:`Settings` instance.

    Cached so configuration is parsed once. Call ``get_settings.cache_clear()``
    in tests to force a reload with a patched environment.
    """
    return Settings()
