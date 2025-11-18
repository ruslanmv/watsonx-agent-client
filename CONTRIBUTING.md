# Contributing to Watsonx Agent Client

First off, thank you for considering contributing to Watsonx Agent Client! It's people like you that make this project such a great tool for the community.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [How Can I Contribute?](#how-can-i-contribute)
- [Style Guidelines](#style-guidelines)
- [Commit Messages](#commit-messages)
- [Pull Request Process](#pull-request-process)
- [Testing](#testing)

## Code of Conduct

This project and everyone participating in it is governed by respect, inclusivity, and professionalism. Please be kind and constructive in all interactions.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR-USERNAME/watsonx-agent-client.git
   cd watsonx-agent-client
   ```

3. Add the upstream repository:
   ```bash
   git remote add upstream https://github.com/ruslanmv/watsonx-agent-client.git
   ```

## Development Setup

We use `uv` for fast, reliable dependency management. Here's how to set up your development environment:

### Prerequisites

- Python 3.11 or 3.12
- uv (install with: `pip install uv`)
- IBM Watsonx credentials (for integration testing)

### Setup Steps

1. **Install development dependencies:**
   ```bash
   make dev-install
   ```

2. **Setup pre-commit hooks:**
   ```bash
   make pre-commit-install
   ```

3. **Initialize your environment configuration:**
   ```bash
   make init
   ```
   Then edit `.env` with your Watsonx credentials.

4. **Verify setup:**
   ```bash
   make test
   ```

## How Can I Contribute?

### Reporting Bugs

Bugs are tracked as GitHub issues. When creating a bug report, please include:

- **Clear title** - One-line summary of the issue
- **Description** - Detailed explanation of the problem
- **Steps to reproduce** - Step-by-step instructions
- **Expected behavior** - What you expected to happen
- **Actual behavior** - What actually happened
- **Environment** - OS, Python version, package version
- **Logs** - Relevant error messages or stack traces

### Suggesting Enhancements

Enhancement suggestions are also tracked as GitHub issues. When suggesting an enhancement:

- **Clear title** - One-line summary of the suggestion
- **Motivation** - Why this enhancement would be useful
- **Detailed description** - How it should work
- **Examples** - Code examples or mockups if applicable

### Code Contributions

1. **Find an issue to work on** - Or create one describing what you'll work on
2. **Create a branch** - Use descriptive branch names:
   ```bash
   git checkout -b feature/add-new-framework-support
   git checkout -b fix/config-validation-error
   git checkout -b docs/improve-quickstart-guide
   ```

3. **Make your changes** - Follow our style guidelines
4. **Write tests** - All new features must include tests
5. **Run the test suite** - Ensure all tests pass:
   ```bash
   make test
   ```

6. **Check code quality** - Run linters and formatters:
   ```bash
   make audit
   ```

7. **Commit your changes** - Follow commit message guidelines
8. **Push and create a PR** - Describe your changes clearly

## Style Guidelines

### Code Style

We use **ruff** for linting and formatting. All code must pass these checks:

```bash
# Format code
make format

# Check linting
make lint

# Type checking
make type-check
```

### Key Principles

1. **Type Hints** - Use comprehensive type hints everywhere
2. **Docstrings** - Google-style docstrings for all public APIs
3. **Pydantic Models** - Use Pydantic V2 for data validation
4. **Async First** - Prefer async/await patterns for I/O operations
5. **Clean Architecture** - Maintain separation of concerns:
   - **Domain** - Business logic (framework-agnostic)
   - **Application** - Use cases and workflows
   - **Infrastructure** - External concerns (API clients, config)
   - **Presentation** - CLI interface

### Example: Adding a New Feature

```python
"""Module docstring explaining purpose."""

from typing import Any

from pydantic import BaseModel, Field

from watsonx_agent.infrastructure.logging import get_logger

logger = get_logger(__name__)


class MyModel(BaseModel):
    """Model for representing something.

    Attributes:
        field_name: Description of this field
    """

    field_name: str = Field(
        ...,
        description="Field description",
    )


async def my_async_function(param: str) -> dict[str, Any]:
    """Do something asynchronously.

    Args:
        param: Description of parameter

    Returns:
        Dictionary containing results.

    Raises:
        ValueError: If param is invalid.
    """
    logger.info("doing_something", param=param)

    if not param:
        msg = "param cannot be empty"
        raise ValueError(msg)

    # Implementation here
    return {"result": param}
```

## Commit Messages

We follow conventional commits for clear history:

### Format
```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Examples
```
feat(cli): add interactive mode for continuous prompts

Added --interactive flag to run command that allows users to
enter multiple prompts in a single session without restarting.

Closes #42
```

```
fix(config): handle missing environment variables gracefully

Previously, the app crashed when .env was missing. Now it
provides a helpful error message guiding users to run `watsonx init`.

Fixes #38
```

## Pull Request Process

1. **Update documentation** - If you change APIs or add features
2. **Add tests** - Maintain or improve code coverage
3. **Update CHANGELOG** - Add your changes under "Unreleased"
4. **Pass CI checks** - All automated checks must pass
5. **Get review** - At least one maintainer must approve
6. **Squash commits** - Keep history clean (we'll help with this)

### PR Title Format
```
<type>: <description>
```

Example: `feat: add support for Claude models`

### PR Description Template
```markdown
## What does this PR do?
Brief description of changes

## Why is this needed?
Motivation and context

## How was this tested?
Description of testing approach

## Screenshots (if applicable)
Visual changes

## Checklist
- [ ] Tests pass locally
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] CHANGELOG updated
```

## Testing

### Running Tests

```bash
# All tests
make test

# Unit tests only
make test-unit

# Integration tests (requires credentials)
make test-integration

# With coverage report
make test
```

### Writing Tests

1. **Unit tests** - Test individual components in isolation
2. **Integration tests** - Test interactions with external services
3. **Async tests** - Use `pytest-asyncio` for async code

Example test:

```python
import pytest
from watsonx_agent.domain.models import Model


@pytest.mark.unit
def test_model_creation():
    """Test creating a valid model instance."""
    model = Model(
        model_id="test-model",
        name="Test Model",
        provider="TestProvider",
    )

    assert model.model_id == "test-model"
    assert model.name == "Test Model"


@pytest.mark.integration
async def test_api_integration(mock_settings):
    """Test actual API integration."""
    # Integration test implementation
    pass
```

## Questions?

Feel free to:
- Open an issue with your question
- Reach out to @ruslanmv on GitHub
- Visit https://ruslanmv.com

Thank you for contributing! 🙌
