"""Unit tests for domain models.

This module tests Pydantic model validation, serialization,
and business logic in the domain layer.
"""

import pytest
from pydantic import HttpUrl, SecretStr, ValidationError

from watsonx_agent.domain.models import (
    Framework,
    GenerationParams,
    Model,
    ModelResponse,
    WatsonxConfig,
)


class TestWatsonxConfig:
    """Test suite for WatsonxConfig model."""

    @pytest.mark.unit
    def test_valid_config(self) -> None:
        """Test creating valid Watsonx configuration."""
        config = WatsonxConfig(
            api_key=SecretStr("test-key"),
            url=HttpUrl("https://us-south.ml.cloud.ibm.com"),
            project_id="test-project",
        )

        assert config.api_key.get_secret_value() == "test-key"
        assert str(config.url) == "https://us-south.ml.cloud.ibm.com/"
        assert config.project_id == "test-project"

    @pytest.mark.unit
    def test_missing_api_key(self) -> None:
        """Test validation fails without API key."""
        with pytest.raises(ValidationError) as exc_info:
            WatsonxConfig(
                url=HttpUrl("https://us-south.ml.cloud.ibm.com"),
                project_id="test-project",
            )  # type: ignore[call-arg]

        assert "api_key" in str(exc_info.value)

    @pytest.mark.unit
    def test_invalid_url(self) -> None:
        """Test validation fails with invalid URL."""
        with pytest.raises(ValidationError):
            WatsonxConfig(
                api_key=SecretStr("test-key"),
                url="not-a-valid-url",  # type: ignore[arg-type]
                project_id="test-project",
            )

    @pytest.mark.unit
    def test_empty_project_id(self) -> None:
        """Test validation fails with empty project ID."""
        with pytest.raises(ValidationError):
            WatsonxConfig(
                api_key=SecretStr("test-key"),
                url=HttpUrl("https://us-south.ml.cloud.ibm.com"),
                project_id="",
            )

    @pytest.mark.unit
    def test_config_immutability(self) -> None:
        """Test that config is immutable after creation."""
        config = WatsonxConfig(
            api_key=SecretStr("test-key"),
            url=HttpUrl("https://us-south.ml.cloud.ibm.com"),
            project_id="test-project",
        )

        with pytest.raises(ValidationError):
            config.project_id = "new-project"  # type: ignore[misc]


class TestGenerationParams:
    """Test suite for GenerationParams model."""

    @pytest.mark.unit
    def test_default_params(self) -> None:
        """Test default parameter values."""
        params = GenerationParams()

        assert params.max_new_tokens == 200
        assert params.temperature == 0.7
        assert params.top_p == 0.95
        assert params.top_k == 50
        assert params.repetition_penalty == 1.0
        assert params.decoding_method == "sample"

    @pytest.mark.unit
    def test_custom_params(self) -> None:
        """Test custom parameter values."""
        params = GenerationParams(
            max_new_tokens=500,
            temperature=0.9,
            top_p=0.8,
            top_k=100,
            repetition_penalty=1.5,
            decoding_method="greedy",
        )

        assert params.max_new_tokens == 500
        assert params.temperature == 0.9
        assert params.top_p == 0.8

    @pytest.mark.unit
    def test_temperature_bounds(self) -> None:
        """Test temperature validation bounds."""
        # Valid temperatures
        GenerationParams(temperature=0.0)
        GenerationParams(temperature=2.0)

        # Invalid temperatures
        with pytest.raises(ValidationError):
            GenerationParams(temperature=-0.1)

        with pytest.raises(ValidationError):
            GenerationParams(temperature=2.1)

    @pytest.mark.unit
    def test_max_tokens_bounds(self) -> None:
        """Test max tokens validation bounds."""
        # Valid
        GenerationParams(max_new_tokens=1)
        GenerationParams(max_new_tokens=4096)

        # Invalid
        with pytest.raises(ValidationError):
            GenerationParams(max_new_tokens=0)

        with pytest.raises(ValidationError):
            GenerationParams(max_new_tokens=5000)

    @pytest.mark.unit
    def test_decoding_method_validation(self) -> None:
        """Test decoding method validation."""
        # Valid
        GenerationParams(decoding_method="greedy")
        GenerationParams(decoding_method="sample")

        # Invalid
        with pytest.raises(ValidationError):
            GenerationParams(decoding_method="invalid")


class TestModel:
    """Test suite for Model domain model."""

    @pytest.mark.unit
    def test_valid_model(self) -> None:
        """Test creating valid model instance."""
        model = Model(
            model_id="ibm/granite-13b-chat-v2",
            name="Granite 13B Chat v2",
            provider="IBM",
            description="IBM's Granite model for chat",
        )

        assert model.model_id == "ibm/granite-13b-chat-v2"
        assert model.name == "Granite 13B Chat v2"
        assert model.provider == "IBM"

    @pytest.mark.unit
    def test_model_immutability(self) -> None:
        """Test that model is immutable."""
        model = Model(
            model_id="test-model",
            name="Test Model",
            provider="TestProvider",
        )

        with pytest.raises(ValidationError):
            model.name = "New Name"  # type: ignore[misc]


class TestModelResponse:
    """Test suite for ModelResponse model."""

    @pytest.mark.unit
    def test_valid_response(self) -> None:
        """Test creating valid model response."""
        response = ModelResponse(
            text="Generated text output",
            framework=Framework.WATSONX_SDK,
            model_id="ibm/granite-13b-chat-v2",
            metadata={"tokens": 100},
        )

        assert response.text == "Generated text output"
        assert response.framework == Framework.WATSONX_SDK
        assert response.metadata["tokens"] == 100

    @pytest.mark.unit
    def test_empty_metadata(self) -> None:
        """Test response with empty metadata."""
        response = ModelResponse(
            text="Test",
            framework=Framework.LANGCHAIN,
            model_id="test-model",
        )

        assert response.metadata == {}
