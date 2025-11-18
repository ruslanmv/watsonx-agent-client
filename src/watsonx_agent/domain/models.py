"""Domain models with Pydantic V2 for strict validation.

This module contains all core business models used throughout the application.
All models use Pydantic V2 for comprehensive validation and serialization.
"""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field, HttpUrl, SecretStr


class Framework(str, Enum):
    """Supported AI/ML frameworks for Watsonx integration."""

    WATSONX_SDK = "watsonx_sdk"
    LANGCHAIN = "langchain"
    LANGGRAPH = "langgraph"
    LANGFLOW = "langflow"
    BEEAI = "beeai"


class WatsonxConfig(BaseModel):
    """Configuration for IBM Watsonx.ai connection.

    Attributes:
        api_key: IBM Cloud API key (securely stored)
        url: Watsonx API endpoint URL
        project_id: IBM Cloud project identifier
    """

    api_key: SecretStr = Field(
        ...,
        description="IBM Cloud API key for Watsonx authentication",
    )
    url: HttpUrl = Field(
        default="https://us-south.ml.cloud.ibm.com",
        description="Watsonx API endpoint URL",
    )
    project_id: str = Field(
        ...,
        min_length=1,
        description="IBM Cloud project ID",
    )

    model_config = {
        "frozen": True,
        "str_strip_whitespace": True,
    }


class GenerationParams(BaseModel):
    """Parameters for model text generation.

    Attributes:
        max_new_tokens: Maximum number of tokens to generate
        temperature: Sampling temperature (0.0 to 2.0)
        top_p: Nucleus sampling parameter
        top_k: Top-k sampling parameter
        repetition_penalty: Penalty for token repetition
        decoding_method: Decoding strategy (greedy or sample)
    """

    max_new_tokens: int = Field(
        default=200,
        ge=1,
        le=4096,
        description="Maximum tokens to generate",
    )
    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0,
        description="Sampling temperature",
    )
    top_p: float = Field(
        default=0.95,
        ge=0.0,
        le=1.0,
        description="Nucleus sampling parameter",
    )
    top_k: int = Field(
        default=50,
        ge=0,
        le=100,
        description="Top-k sampling parameter",
    )
    repetition_penalty: float = Field(
        default=1.0,
        ge=1.0,
        le=2.0,
        description="Repetition penalty",
    )
    decoding_method: str = Field(
        default="sample",
        pattern="^(greedy|sample)$",
        description="Decoding method",
    )

    model_config = {
        "frozen": True,
    }


class Model(BaseModel):
    """Watsonx foundation model representation.

    Attributes:
        model_id: Unique model identifier
        name: Human-readable model name
        provider: Model provider (IBM, Meta, Mistral, etc.)
        description: Model description and capabilities
    """

    model_id: str = Field(
        ...,
        min_length=1,
        description="Unique model identifier",
    )
    name: str = Field(
        ...,
        min_length=1,
        description="Model display name",
    )
    provider: str = Field(
        ...,
        min_length=1,
        description="Model provider organization",
    )
    description: str = Field(
        default="",
        description="Model description",
    )

    model_config = {
        "frozen": True,
    }


class ModelResponse(BaseModel):
    """Response from model inference.

    Attributes:
        text: Generated text output
        framework: Framework used for generation
        model_id: Model that generated the response
        metadata: Additional response metadata
    """

    text: str = Field(
        ...,
        description="Generated text output",
    )
    framework: Framework = Field(
        ...,
        description="Framework used for generation",
    )
    model_id: str = Field(
        ...,
        description="Model identifier",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Additional metadata",
    )

    model_config = {
        "frozen": True,
    }
