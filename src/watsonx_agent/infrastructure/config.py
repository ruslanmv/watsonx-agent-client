"""Application configuration using Pydantic Settings V2.

This module provides environment-based configuration management with
comprehensive validation and type safety.
"""

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, HttpUrl, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables and .env file.

    All sensitive values are stored as SecretStr for security.
    Configuration is frozen after initialization for immutability.
    """

    # Watsonx Configuration
    watsonx_api_key: SecretStr = Field(
        ...,
        description="IBM Cloud API key for Watsonx",
        validation_alias="WATSONX_APIKEY",
    )
    watsonx_url: HttpUrl = Field(
        default="https://us-south.ml.cloud.ibm.com",
        description="Watsonx API endpoint",
        validation_alias="WATSONX_URL",
    )
    watsonx_project_id: str = Field(
        ...,
        min_length=1,
        description="IBM Cloud project ID",
        validation_alias="PROJECT_ID",
    )

    # Logging Configuration
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(
        default="INFO",
        description="Application logging level",
    )
    log_format: Literal["json", "console"] = Field(
        default="console",
        description="Log output format",
    )

    # Application Configuration
    default_model: str = Field(
        default="ibm/granite-13b-chat-v2",
        description="Default model for inference",
    )
    max_retries: int = Field(
        default=3,
        ge=0,
        le=10,
        description="Maximum API retry attempts",
    )
    timeout: int = Field(
        default=30,
        ge=5,
        le=300,
        description="API request timeout in seconds",
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        frozen=True,
    )


@lru_cache
def get_settings() -> Settings:
    """Get cached application settings.

    Uses LRU cache to ensure settings are loaded only once.

    Returns:
        Application settings instance.

    Raises:
        ValidationError: If required environment variables are missing.
    """
    return Settings()
