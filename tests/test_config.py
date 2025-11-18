"""Unit tests for configuration module.

This module tests application settings, environment variable loading,
and configuration validation.
"""

import pytest
from pydantic import ValidationError

from watsonx_agent.infrastructure.config import Settings, get_settings


class TestSettings:
    """Test suite for Settings configuration."""

    @pytest.mark.unit
    def test_valid_settings(self, mock_settings: Settings) -> None:
        """Test loading valid settings from environment.

        Args:
            mock_settings: Mock settings fixture
        """
        assert mock_settings.watsonx_api_key.get_secret_value() == "test-api-key-12345"
        assert str(mock_settings.watsonx_url) == "https://us-south.ml.cloud.ibm.com/"
        assert mock_settings.watsonx_project_id == "test-project-id"

    @pytest.mark.unit
    def test_default_values(self, mock_settings: Settings) -> None:
        """Test default configuration values.

        Args:
            mock_settings: Mock settings fixture
        """
        assert mock_settings.log_level == "INFO"
        assert mock_settings.log_format == "console"
        assert mock_settings.default_model == "ibm/granite-13b-chat-v2"
        assert mock_settings.max_retries == 3
        assert mock_settings.timeout == 30

    @pytest.mark.unit
    def test_settings_immutability(self, mock_settings: Settings) -> None:
        """Test that settings are frozen after creation.

        Args:
            mock_settings: Mock settings fixture
        """
        with pytest.raises(ValidationError):
            mock_settings.log_level = "DEBUG"  # type: ignore[misc]

    @pytest.mark.unit
    def test_missing_required_env_vars(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Test validation fails without required environment variables.

        Args:
            monkeypatch: Pytest monkeypatch fixture
        """
        # Clear cache
        get_settings.cache_clear()

        # Remove required env vars
        monkeypatch.delenv("WATSONX_APIKEY", raising=False)
        monkeypatch.delenv("PROJECT_ID", raising=False)

        with pytest.raises(ValidationError):
            get_settings()

    @pytest.mark.unit
    def test_get_settings_caching(
        self,
        mock_settings: Settings,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Test that get_settings uses LRU cache.

        Args:
            mock_settings: Mock settings fixture
            monkeypatch: Pytest monkeypatch fixture
        """
        settings1 = get_settings()
        settings2 = get_settings()

        # Same instance due to caching
        assert settings1 is settings2

    @pytest.mark.unit
    def test_log_level_validation(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Test log level validation.

        Args:
            monkeypatch: Pytest monkeypatch fixture
        """
        monkeypatch.setenv("WATSONX_APIKEY", "test-key")
        monkeypatch.setenv("PROJECT_ID", "test-project")
        monkeypatch.setenv("LOG_LEVEL", "DEBUG")

        get_settings.cache_clear()
        settings = get_settings()

        assert settings.log_level == "DEBUG"

    @pytest.mark.unit
    def test_timeout_bounds(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Test timeout validation bounds.

        Args:
            monkeypatch: Pytest monkeypatch fixture
        """
        monkeypatch.setenv("WATSONX_APIKEY", "test-key")
        monkeypatch.setenv("PROJECT_ID", "test-project")

        # Valid timeout
        monkeypatch.setenv("TIMEOUT", "60")
        get_settings.cache_clear()
        settings = get_settings()
        assert settings.timeout == 60

        # Invalid timeout (too low)
        monkeypatch.setenv("TIMEOUT", "2")
        get_settings.cache_clear()
        with pytest.raises(ValidationError):
            get_settings()
