"""Framework orchestrator for multi-framework model execution.

This module provides a unified interface to execute prompts across different
AI frameworks (Watsonx SDK, LangChain, LangGraph, Langflow, BeeAI).
"""

from typing import Any

from watsonx_agent.domain.models import Framework, GenerationParams, ModelResponse
from watsonx_agent.infrastructure.config import Settings
from watsonx_agent.infrastructure.logging import get_logger
from watsonx_agent.infrastructure.watsonx import WatsonxClient

logger = get_logger(__name__)


class FrameworkOrchestrator:
    """Orchestrate model execution across multiple AI frameworks.

    This class provides a unified interface for executing prompts using different
    AI frameworks while maintaining consistent configuration and error handling.

    Attributes:
        settings: Application settings
        watsonx_client: Watsonx API client
    """

    def __init__(self, settings: Settings) -> None:
        """Initialize framework orchestrator.

        Args:
            settings: Application configuration
        """
        self.settings = settings
        self.watsonx_client: WatsonxClient | None = None
        logger.info("Framework orchestrator initialized")

    async def execute(
        self,
        prompt: str,
        framework: Framework,
        model_id: str | None = None,
        params: GenerationParams | None = None,
    ) -> ModelResponse:
        """Execute prompt using specified framework.

        Args:
            prompt: Input prompt for the model
            framework: AI framework to use
            model_id: Model identifier (uses default if not specified)
            params: Generation parameters (uses defaults if not specified)

        Returns:
            Model response with generated text.

        Raises:
            ValueError: If framework is not supported.
        """
        model_id = model_id or self.settings.default_model
        params = params or GenerationParams()

        logger.info(
            "executing_prompt",
            framework=framework.value,
            model_id=model_id,
            prompt_length=len(prompt),
        )

        if framework == Framework.WATSONX_SDK:
            return await self._execute_watsonx_sdk(prompt, model_id, params)
        elif framework == Framework.LANGCHAIN:
            return await self._execute_langchain(prompt, model_id, params)
        elif framework == Framework.LANGGRAPH:
            return await self._execute_langgraph(prompt, model_id, params)
        elif framework == Framework.LANGFLOW:
            return await self._execute_langflow(prompt, model_id, params)
        elif framework == Framework.BEEAI:
            return await self._execute_beeai(prompt, model_id, params)
        else:
            msg = f"Unsupported framework: {framework}"
            raise ValueError(msg)

    async def _execute_watsonx_sdk(
        self,
        prompt: str,
        model_id: str,
        params: GenerationParams,
    ) -> ModelResponse:
        """Execute using Watsonx SDK.

        Args:
            prompt: Input prompt
            model_id: Model identifier
            params: Generation parameters

        Returns:
            Model response.
        """
        from watsonx_agent.domain.models import WatsonxConfig

        config = WatsonxConfig(
            api_key=self.settings.watsonx_api_key,
            url=self.settings.watsonx_url,
            project_id=self.settings.watsonx_project_id,
        )

        async with WatsonxClient(config) as client:
            return await client.generate(prompt, model_id, params)

    async def _execute_langchain(
        self,
        prompt: str,
        model_id: str,
        params: GenerationParams,
    ) -> ModelResponse:
        """Execute using LangChain.

        Args:
            prompt: Input prompt
            model_id: Model identifier
            params: Generation parameters

        Returns:
            Model response.
        """
        import asyncio

        from langchain_ibm import WatsonxLLM

        logger.info("executing_langchain", model_id=model_id)

        try:
            llm = WatsonxLLM(
                model_id=model_id,
                url=str(self.settings.watsonx_url),
                apikey=self.settings.watsonx_api_key.get_secret_value(),
                project_id=self.settings.watsonx_project_id,
                params={
                    "max_new_tokens": params.max_new_tokens,
                    "temperature": params.temperature,
                    "top_p": params.top_p,
                    "top_k": params.top_k,
                },
            )

            # Run in executor to avoid blocking
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(None, llm.invoke, prompt)

            return ModelResponse(
                text=str(result),
                framework=Framework.LANGCHAIN,
                model_id=model_id,
                metadata={"prompt_length": len(prompt)},
            )
        except Exception as e:
            logger.error("langchain_execution_failed", error=str(e))
            raise

    async def _execute_langgraph(
        self,
        prompt: str,
        model_id: str,
        params: GenerationParams,
    ) -> ModelResponse:
        """Execute using LangGraph.

        Args:
            prompt: Input prompt
            model_id: Model identifier
            params: Generation parameters

        Returns:
            Model response.
        """
        import asyncio
        from typing import TypedDict

        from langchain_core.messages import HumanMessage
        from langchain_ibm import WatsonxLLM
        from langgraph.graph import END, StateGraph

        logger.info("executing_langgraph", model_id=model_id)

        class GraphState(TypedDict):
            """State for LangGraph workflow."""

            messages: list[HumanMessage]
            output: str

        def process_node(state: GraphState) -> GraphState:
            """Process messages through LLM.

            Args:
                state: Current graph state

            Returns:
                Updated state.
            """
            llm = WatsonxLLM(
                model_id=model_id,
                url=str(self.settings.watsonx_url),
                apikey=self.settings.watsonx_api_key.get_secret_value(),
                project_id=self.settings.watsonx_project_id,
                params={
                    "max_new_tokens": params.max_new_tokens,
                    "temperature": params.temperature,
                },
            )
            result = llm.invoke(state["messages"][0].content)
            state["output"] = str(result)
            return state

        try:
            workflow = StateGraph(GraphState)
            workflow.add_node("llm", process_node)
            workflow.set_entry_point("llm")
            workflow.add_edge("llm", END)
            app = workflow.compile()

            # Run in executor
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(
                None,
                app.invoke,
                {"messages": [HumanMessage(content=prompt)], "output": ""},
            )

            return ModelResponse(
                text=result["output"],
                framework=Framework.LANGGRAPH,
                model_id=model_id,
                metadata={"prompt_length": len(prompt)},
            )
        except Exception as e:
            logger.error("langgraph_execution_failed", error=str(e))
            raise

    async def _execute_langflow(
        self,
        prompt: str,
        model_id: str,
        params: GenerationParams,
    ) -> ModelResponse:
        """Execute using Langflow.

        Args:
            prompt: Input prompt
            model_id: Model identifier
            params: Generation parameters

        Returns:
            Model response.
        """
        import asyncio

        from langchain_ibm import WatsonxLLM

        logger.info("executing_langflow", model_id=model_id)

        try:
            # Simulate Langflow workflow using LangChain components
            llm = WatsonxLLM(
                model_id=model_id,
                url=str(self.settings.watsonx_url),
                apikey=self.settings.watsonx_api_key.get_secret_value(),
                project_id=self.settings.watsonx_project_id,
                params={
                    "max_new_tokens": params.max_new_tokens,
                    "temperature": params.temperature,
                },
            )

            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(None, llm.invoke, prompt)

            return ModelResponse(
                text=str(result),
                framework=Framework.LANGFLOW,
                model_id=model_id,
                metadata={"prompt_length": len(prompt), "workflow": "simulated"},
            )
        except Exception as e:
            logger.error("langflow_execution_failed", error=str(e))
            raise

    async def _execute_beeai(
        self,
        prompt: str,
        model_id: str,
        params: GenerationParams,
    ) -> ModelResponse:
        """Execute using BeeAI framework.

        Args:
            prompt: Input prompt
            model_id: Model identifier
            params: Generation parameters

        Returns:
            Model response.
        """
        logger.info("executing_beeai", model_id=model_id)

        try:
            # Note: BeeAI implementation requires specific agent setup
            # This is a simplified version showing the pattern
            from langchain_ibm import WatsonxLLM

            llm = WatsonxLLM(
                model_id=model_id,
                url=str(self.settings.watsonx_url),
                apikey=self.settings.watsonx_api_key.get_secret_value(),
                project_id=self.settings.watsonx_project_id,
                params={
                    "max_new_tokens": params.max_new_tokens,
                    "temperature": params.temperature,
                },
            )

            import asyncio

            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(None, llm.invoke, prompt)

            return ModelResponse(
                text=str(result),
                framework=Framework.BEEAI,
                model_id=model_id,
                metadata={"prompt_length": len(prompt), "agent": "basic"},
            )
        except Exception as e:
            logger.error("beeai_execution_failed", error=str(e))
            raise
