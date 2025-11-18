"""Pytest configuration and fixtures for test suite.

This module provides reusable fixtures and test configuration
for the entire test suite.
"""

import pytest
from pydantic import HttpUrl, SecretStr

from watsonx_agent.domain.models import GenerationParams, WatsonxConfig
from watsonx_agent.infrastructure.config import Settings


@pytest.fixture
def mock_watsonx_config() -> WatsonxConfig:
    """Create a mock Watsonx configuration for testing.

    Returns:
        Mock WatsonxConfig instance.
    """
    return WatsonxConfig(
        api_key=SecretStr("test-api-key-12345"),
        url=HttpUrl("https://us-south.ml.cloud.ibm.com"),
        project_id="test-project-id",
    )


@pytest.fixture
def mock_generation_params() -> GenerationParams:
    """Create mock generation parameters.

    Returns:
        Mock GenerationParams instance.
    """
    return GenerationParams(
        max_new_tokens=100,
        temperature=0.7,
        top_p=0.95,
        top_k=50,
        repetition_penalty=1.0,
        decoding_method="sample",
    )


@pytest.fixture
def mock_settings(monkeypatch: pytest.MonkeyPatch) -> Settings:
    """Create mock settings for testing.

    Args:
        monkeypatch: Pytest monkeypatch fixture

    Returns:
        Mock Settings instance.
    """
    # Set environment variables
    monkeypatch.setenv("WATSONX_APIKEY", "test-api-key-12345")
    monkeypatch.setenv("WATSONX_URL", "https://us-south.ml.cloud.ibm.com")
    monkeypatch.setenv("PROJECT_ID", "test-project-id")

    # Clear the LRU cache to force reload
    from watsonx_agent.infrastructure.config import get_settings

    get_settings.cache_clear()

    return get_settings()
