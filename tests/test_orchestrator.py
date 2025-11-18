"""Unit tests for framework orchestrator.

This module tests the orchestrator's ability to coordinate
execution across different AI frameworks.
"""

import pytest

from watsonx_agent.application.orchestrator import FrameworkOrchestrator
from watsonx_agent.domain.models import Framework, GenerationParams
from watsonx_agent.infrastructure.config import Settings


class TestFrameworkOrchestrator:
    """Test suite for FrameworkOrchestrator."""

    @pytest.mark.unit
    def test_orchestrator_initialization(self, mock_settings: Settings) -> None:
        """Test orchestrator initialization.

        Args:
            mock_settings: Mock settings fixture
        """
        orchestrator = FrameworkOrchestrator(mock_settings)

        assert orchestrator.settings == mock_settings
        assert orchestrator.watsonx_client is None

    @pytest.mark.unit
    async def test_execute_invalid_framework(
        self,
        mock_settings: Settings,
        mock_generation_params: GenerationParams,
    ) -> None:
        """Test execution with invalid framework raises error.

        Args:
            mock_settings: Mock settings fixture
            mock_generation_params: Mock generation parameters
        """
        orchestrator = FrameworkOrchestrator(mock_settings)

        # Note: This test would need mocking of the actual execution
        # For now, it demonstrates the async test pattern
        with pytest.raises(Exception):
            # Create an invalid framework by casting
            invalid_framework = "invalid_framework"  # type: ignore[assignment]
            await orchestrator.execute(
                prompt="Test prompt",
                framework=invalid_framework,  # type: ignore[arg-type]
                params=mock_generation_params,
            )

    @pytest.mark.unit
    def test_framework_enum_values(self) -> None:
        """Test that all framework enum values are valid."""
        frameworks = [
            Framework.WATSONX_SDK,
            Framework.LANGCHAIN,
            Framework.LANGGRAPH,
            Framework.LANGFLOW,
            Framework.BEEAI,
        ]

        assert len(frameworks) == 5
        assert Framework.WATSONX_SDK.value == "watsonx_sdk"
        assert Framework.LANGCHAIN.value == "langchain"


@pytest.mark.integration
class TestOrchestoratorIntegration:
    """Integration tests for orchestrator (requires credentials)."""

    @pytest.mark.slow
    async def test_watsonx_sdk_execution(
        self,
        mock_settings: Settings,
    ) -> None:
        """Test actual Watsonx SDK execution (integration test).

        Note: This test is marked as 'integration' and 'slow' and will
        only run when explicitly requested. It requires valid credentials.

        Args:
            mock_settings: Mock settings fixture
        """
        # This is a placeholder for actual integration testing
        # In real scenario, this would test actual API calls
        orchestrator = FrameworkOrchestrator(mock_settings)
        assert orchestrator is not None

        # Actual execution would look like:
        # response = await orchestrator.execute(
        #     prompt="What is AI?",
        #     framework=Framework.WATSONX_SDK,
        # )
        # assert response.text
        # assert response.framework == Framework.WATSONX_SDK
