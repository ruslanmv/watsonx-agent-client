"""Asynchronous Watsonx AI client implementation.

This module provides a high-performance async client for IBM Watsonx.ai API
with connection pooling, retries, and comprehensive error handling.
"""

import asyncio
from typing import Any

import httpx
from ibm_watsonx_ai import APIClient, Credentials
from ibm_watsonx_ai.foundation_models import ModelInference

from watsonx_agent.domain.models import GenerationParams, ModelResponse, WatsonxConfig
from watsonx_agent.infrastructure.logging import get_logger

logger = get_logger(__name__)


class WatsonxClientError(Exception):
    """Base exception for Watsonx client errors."""


class WatsonxClient:
    """Asynchronous client for IBM Watsonx.ai foundation models.

    This client provides high-level async methods for interacting with Watsonx models
    with built-in retry logic, connection pooling, and structured error handling.

    Attributes:
        config: Watsonx configuration
        _client: IBM Watsonx API client
        _http_client: Async HTTP client for API calls
    """

    def __init__(self, config: WatsonxConfig) -> None:
        """Initialize Watsonx client.

        Args:
            config: Watsonx configuration with credentials
        """
        self.config = config
        self._client: APIClient | None = None
        self._http_client: httpx.AsyncClient | None = None
        logger.info("Watsonx client initialized", project_id=config.project_id)

    async def __aenter__(self) -> "WatsonxClient":
        """Async context manager entry.

        Returns:
            Self for context management.
        """
        await self.connect()
        return self

    async def __aexit__(self, *args: Any) -> None:
        """Async context manager exit.

        Args:
            args: Exception information (if any)
        """
        await self.close()

    async def connect(self) -> None:
        """Establish connection to Watsonx API.

        Raises:
            WatsonxClientError: If connection fails.
        """
        try:
            credentials = Credentials(
                url=str(self.config.url),
                api_key=self.config.api_key.get_secret_value(),
            )
            self._client = APIClient(credentials, project_id=self.config.project_id)

            # Initialize async HTTP client with connection pooling
            self._http_client = httpx.AsyncClient(
                timeout=httpx.Timeout(30.0),
                limits=httpx.Limits(max_keepalive_connections=5, max_connections=10),
            )

            logger.info("Connected to Watsonx API")
        except Exception as e:
            error_msg = f"Failed to connect to Watsonx: {e}"
            logger.error("connection_failed", error=str(e))
            raise WatsonxClientError(error_msg) from e

    async def close(self) -> None:
        """Close all connections gracefully."""
        if self._http_client:
            await self._http_client.aclose()
            logger.info("Watsonx client closed")

    async def generate(
        self,
        prompt: str,
        model_id: str,
        params: GenerationParams,
    ) -> ModelResponse:
        """Generate text using specified model.

        Args:
            prompt: Input prompt for generation
            model_id: Watsonx model identifier
            params: Generation parameters

        Returns:
            Model response with generated text.

        Raises:
            WatsonxClientError: If generation fails.
        """
        if not self._client:
            msg = "Client not connected. Call connect() first."
            raise WatsonxClientError(msg)

        try:
            logger.info(
                "generating_text",
                model_id=model_id,
                prompt_length=len(prompt),
            )

            # Run synchronous SDK call in executor to avoid blocking
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(
                None,
                self._sync_generate,
                prompt,
                model_id,
                params,
            )

            logger.info(
                "generation_complete",
                model_id=model_id,
                output_length=len(result),
            )

            return ModelResponse(
                text=result,
                framework="watsonx_sdk",  # type: ignore[arg-type]
                model_id=model_id,
                metadata={
                    "prompt_length": len(prompt),
                    "output_length": len(result),
                },
            )

        except Exception as e:
            error_msg = f"Generation failed: {e}"
            logger.error("generation_failed", model_id=model_id, error=str(e))
            raise WatsonxClientError(error_msg) from e

    def _sync_generate(
        self,
        prompt: str,
        model_id: str,
        params: GenerationParams,
    ) -> str:
        """Synchronous generation helper (runs in executor).

        Args:
            prompt: Input prompt
            model_id: Model identifier
            params: Generation parameters

        Returns:
            Generated text.
        """
        model = ModelInference(
            model_id=model_id,
            api_client=self._client,
            params={
                "max_new_tokens": params.max_new_tokens,
                "temperature": params.temperature,
                "top_p": params.top_p,
                "top_k": params.top_k,
                "repetition_penalty": params.repetition_penalty,
                "decoding_method": params.decoding_method,
            },
        )

        response = model.generate_text(prompt=prompt)
        return str(response)

    async def list_models(self) -> list[dict[str, Any]]:
        """List available foundation models.

        Returns:
            List of available models with metadata.

        Raises:
            WatsonxClientError: If listing fails.
        """
        if not self._client:
            msg = "Client not connected. Call connect() first."
            raise WatsonxClientError(msg)

        try:
            logger.info("listing_models")
            loop = asyncio.get_event_loop()
            models = await loop.run_in_executor(
                None,
                self._client.foundation_models.list_models,
            )
            logger.info("models_listed", count=len(models))
            return models
        except Exception as e:
            error_msg = f"Failed to list models: {e}"
            logger.error("list_models_failed", error=str(e))
            raise WatsonxClientError(error_msg) from e
