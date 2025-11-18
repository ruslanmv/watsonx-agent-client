"""Beautiful console output utilities using Rich.

This module provides styled console output, progress bars, tables, and
other visual components for an exceptional CLI experience.
"""

from typing import Any

from rich.console import Console
from rich.panel import Panel
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn
from rich.table import Table
from rich.theme import Theme

# Custom theme for watsonx branding
watsonx_theme = Theme(
    {
        "info": "cyan",
        "warning": "yellow",
        "error": "bold red",
        "success": "bold green",
        "primary": "bold blue",
        "secondary": "magenta",
        "highlight": "bold cyan",
    }
)

console = Console(theme=watsonx_theme)


def print_banner() -> None:
    """Display application banner."""
    banner = """
    ╦ ╦┌─┐┌┬┐┌─┐┌─┐┌┐┌─┐ ┬  ╔═╗┌─┐┌─┐┌┬┐  ╔═╗┬  ┬┌─┐┌┐┌┌┬┐
    ║║║├─┤ │ └─┐│ │││┌┴┬┘  ╠═╣│ ┬├┤ │││  ║  │  │├┤ │││ │
    ╚╩╝┴ ┴ ┴ └─┘└─┘┘└┘ └─┘  ╩ ╩└─┘└─┘┴ ┴  ╚═╝┴─┘┴└─┘┘└┘ ┴

    Enterprise Multi-Framework Orchestrator for IBM Watsonx.ai
    Version 2.0.0 | Author: Ruslan Magana | https://ruslanmv.com
    """
    console.print(Panel(banner, border_style="primary", padding=(1, 2)))


def print_success(message: str) -> None:
    """Print success message.

    Args:
        message: Success message to display
    """
    console.print(f"✓ {message}", style="success")


def print_error(message: str) -> None:
    """Print error message.

    Args:
        message: Error message to display
    """
    console.print(f"✗ {message}", style="error")


def print_info(message: str) -> None:
    """Print info message.

    Args:
        message: Info message to display
    """
    console.print(f"ℹ {message}", style="info")


def print_warning(message: str) -> None:
    """Print warning message.

    Args:
        message: Warning message to display
    """
    console.print(f"⚠ {message}", style="warning")


def create_progress() -> Progress:
    """Create a styled progress bar.

    Returns:
        Configured Progress instance.
    """
    return Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        console=console,
    )


def create_table(title: str, columns: list[str]) -> Table:
    """Create a styled table.

    Args:
        title: Table title
        columns: Column names

    Returns:
        Configured Table instance.
    """
    table = Table(title=title, show_header=True, header_style="bold primary")
    for column in columns:
        table.add_column(column, style="secondary")
    return table


def display_model_response(
    response: str,
    framework: str,
    model_id: str,
) -> None:
    """Display model response in a beautiful panel.

    Args:
        response: Generated text
        framework: Framework used
        model_id: Model identifier
    """
    panel = Panel(
        response,
        title=f"[primary]Response from {framework}[/primary]",
        subtitle=f"[secondary]Model: {model_id}[/secondary]",
        border_style="success",
        padding=(1, 2),
    )
    console.print(panel)


def display_frameworks_table(frameworks: list[dict[str, Any]]) -> None:
    """Display available frameworks in a table.

    Args:
        frameworks: List of framework information
    """
    table = create_table("Available Frameworks", ["Framework", "Description", "Status"])

    for framework in frameworks:
        table.add_row(
            framework["name"],
            framework["description"],
            "✓" if framework["available"] else "✗",
        )

    console.print(table)
