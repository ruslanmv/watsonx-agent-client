"""Beautiful CLI application using Typer and Rich.

This module provides the main command-line interface for the Watsonx Agent Client
with beautiful visual output, progress indicators, and comprehensive commands.
"""

import asyncio
from pathlib import Path
from typing import Annotated, Optional

import typer
from rich.prompt import Confirm, Prompt

from watsonx_agent.application.orchestrator import FrameworkOrchestrator
from watsonx_agent.domain.models import Framework, GenerationParams
from watsonx_agent.infrastructure.config import get_settings
from watsonx_agent.infrastructure.logging import get_logger, setup_logging
from watsonx_agent.presentation.console import (
    console,
    create_progress,
    display_frameworks_table,
    display_model_response,
    print_banner,
    print_error,
    print_info,
    print_success,
)

app = typer.Typer(
    name="watsonx",
    help="Enterprise-grade multi-framework orchestrator for IBM Watsonx.ai",
    add_completion=False,
    rich_markup_mode="rich",
)

logger = get_logger(__name__)


def version_callback(value: bool) -> None:
    """Display version information.

    Args:
        value: Whether to show version

    Raises:
        typer.Exit: Exits after displaying version
    """
    if value:
        console.print("Watsonx Agent Client [bold]v2.0.0[/bold]")
        console.print("Author: [bold]Ruslan Magana[/bold]")
        console.print("Website: [link]https://ruslanmv.com[/link]")
        raise typer.Exit


@app.callback()
def main(
    version: Annotated[
        Optional[bool],
        typer.Option("--version", "-v", callback=version_callback, is_eager=True),
    ] = None,
) -> None:
    """Watsonx Agent Client - Enterprise Multi-Framework Orchestrator."""
    print_banner()


@app.command()
def run(
    prompt: Annotated[
        Optional[str],
        typer.Option("--prompt", "-p", help="Prompt to send to the model"),
    ] = None,
    framework: Annotated[
        Framework,
        typer.Option("--framework", "-f", help="AI framework to use"),
    ] = Framework.WATSONX_SDK,
    model: Annotated[
        Optional[str],
        typer.Option("--model", "-m", help="Model ID to use"),
    ] = None,
    temperature: Annotated[
        float,
        typer.Option("--temperature", "-t", help="Sampling temperature (0.0-2.0)"),
    ] = 0.7,
    max_tokens: Annotated[
        int,
        typer.Option("--max-tokens", help="Maximum tokens to generate"),
    ] = 200,
    interactive: Annotated[
        bool,
        typer.Option("--interactive", "-i", help="Interactive mode"),
    ] = False,
) -> None:
    """Run inference using specified framework.

    Examples:
        watsonx run --prompt "Explain AI" --framework langchain
        watsonx run -p "Hello" -f watsonx_sdk -m ibm/granite-13b-chat-v2
        watsonx run --interactive
    """
    # Setup logging
    settings = get_settings()
    setup_logging(log_level=settings.log_level, log_format=settings.log_format)

    # Interactive mode
    if interactive or not prompt:
        print_info("Entering interactive mode (type 'exit' to quit)")
        _run_interactive(framework, model, temperature, max_tokens)
        return

    # Single execution mode
    asyncio.run(_execute_prompt(prompt, framework, model, temperature, max_tokens))


def _run_interactive(
    framework: Framework,
    model: Optional[str],
    temperature: float,
    max_tokens: int,
) -> None:
    """Run interactive mode.

    Args:
        framework: Framework to use
        model: Model ID
        temperature: Temperature setting
        max_tokens: Maximum tokens
    """
    print_info(f"Using framework: [bold]{framework.value}[/bold]")

    while True:
        try:
            prompt = Prompt.ask("\n[primary]Enter your prompt[/primary]")

            if prompt.lower() in ["exit", "quit", "q"]:
                print_info("Exiting interactive mode")
                break

            asyncio.run(_execute_prompt(prompt, framework, model, temperature, max_tokens))

        except KeyboardInterrupt:
            print_info("\nExiting interactive mode")
            break


async def _execute_prompt(
    prompt: str,
    framework: Framework,
    model: Optional[str],
    temperature: float,
    max_tokens: int,
) -> None:
    """Execute a single prompt.

    Args:
        prompt: Input prompt
        framework: Framework to use
        model: Model ID
        temperature: Temperature setting
        max_tokens: Maximum tokens
    """
    try:
        settings = get_settings()
        orchestrator = FrameworkOrchestrator(settings)

        params = GenerationParams(
            max_new_tokens=max_tokens,
            temperature=temperature,
        )

        with create_progress() as progress:
            task = progress.add_task(
                f"[cyan]Generating with {framework.value}...",
                total=None,
            )

            response = await orchestrator.execute(
                prompt=prompt,
                framework=framework,
                model_id=model,
                params=params,
            )

            progress.remove_task(task)

        display_model_response(
            response=response.text,
            framework=framework.value,
            model_id=response.model_id,
        )

        print_success("Generation completed successfully")

    except Exception as e:
        print_error(f"Generation failed: {e}")
        logger.error("cli_execution_failed", error=str(e))
        raise typer.Exit(code=1) from e


@app.command()
def frameworks() -> None:
    """List all available frameworks and their status."""
    frameworks_info = [
        {
            "name": "Watsonx SDK",
            "description": "Direct IBM Watsonx.ai SDK integration",
            "available": True,
        },
        {
            "name": "LangChain",
            "description": "High-level composable LLM framework",
            "available": True,
        },
        {
            "name": "LangGraph",
            "description": "Stateful graph-based workflows",
            "available": True,
        },
        {
            "name": "Langflow",
            "description": "Visual flow-based design",
            "available": True,
        },
        {
            "name": "BeeAI",
            "description": "Production multi-agent systems",
            "available": True,
        },
    ]

    display_frameworks_table(frameworks_info)


@app.command()
def config() -> None:
    """Display current configuration (without secrets)."""
    try:
        settings = get_settings()

        console.print("\n[bold primary]Current Configuration[/bold primary]\n")
        console.print(f"Watsonx URL: [secondary]{settings.watsonx_url}[/secondary]")
        console.print(
            f"Project ID: [secondary]{settings.watsonx_project_id}[/secondary]"
        )
        console.print(f"Default Model: [secondary]{settings.default_model}[/secondary]")
        console.print(f"Log Level: [secondary]{settings.log_level}[/secondary]")
        console.print(f"Max Retries: [secondary]{settings.max_retries}[/secondary]")
        console.print(f"Timeout: [secondary]{settings.timeout}s[/secondary]")
        console.print(
            "\nAPI Key: [dim]●●●●●●●● (hidden for security)[/dim]",
        )

        print_success("Configuration loaded successfully")

    except Exception as e:
        print_error(f"Failed to load configuration: {e}")
        print_info(
            "Make sure you have a .env file with required credentials:\n"
            "  - WATSONX_APIKEY\n"
            "  - PROJECT_ID\n"
            "  - WATSONX_URL (optional)"
        )
        raise typer.Exit(code=1) from e


@app.command()
def init() -> None:
    """Initialize project with .env template."""
    env_path = Path(".env")

    if env_path.exists():
        overwrite = Confirm.ask(".env file already exists. Overwrite?")
        if not overwrite:
            print_info("Initialization cancelled")
            return

    env_template = """# IBM Watsonx Configuration
WATSONX_APIKEY=your-api-key-here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
PROJECT_ID=your-project-id-here

# Optional Configuration
LOG_LEVEL=INFO
LOG_FORMAT=console
"""

    env_path.write_text(env_template)
    print_success(f".env file created at {env_path.absolute()}")
    print_info("Please edit .env and add your Watsonx credentials")


if __name__ == "__main__":
    app()
