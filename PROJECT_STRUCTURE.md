# Project Structure

This document provides a complete overview of the Watsonx Agent Client architecture and file organization.

## Directory Tree

```
watsonx-agent-client/
│
├── src/                              # Source code (Clean Architecture)
│   └── watsonx_agent/
│       ├── __init__.py              # Package initialization
│       │
│       ├── domain/                  # Business Logic Layer (Framework-Agnostic)
│       │   ├── __init__.py
│       │   └── models.py            # Pydantic V2 models
│       │                            # - Framework enum
│       │                            # - WatsonxConfig
│       │                            # - GenerationParams
│       │                            # - Model
│       │                            # - ModelResponse
│       │
│       ├── application/             # Use Cases Layer
│       │   ├── __init__.py
│       │   └── orchestrator.py      # FrameworkOrchestrator
│       │                            # Multi-framework execution coordinator
│       │
│       ├── infrastructure/          # External Concerns Layer
│       │   ├── __init__.py
│       │   ├── config.py            # Settings (Pydantic Settings V2)
│       │   ├── logging.py           # Structured logging (structlog)
│       │   └── watsonx.py           # Async WatsonxClient
│       │
│       └── presentation/            # User Interface Layer
│           ├── __init__.py
│           ├── cli.py               # Typer CLI application
│           └── console.py           # Rich terminal utilities
│
├── tests/                           # Test Suite
│   ├── __init__.py
│   ├── conftest.py                  # Pytest fixtures
│   ├── test_domain_models.py       # Domain layer tests
│   ├── test_config.py               # Configuration tests
│   └── test_orchestrator.py         # Orchestrator tests
│
├── assets/                          # Static assets (images, etc.)
│
├── examples/                        # Legacy examples (deprecated)
│
├── documentation/                   # Additional documentation
│
├── .github/                         # GitHub-specific files
│   └── workflows/                   # CI/CD pipelines (future)
│
├── Makefile                         # Development commands
├── Dockerfile                       # Multi-stage production build
├── pyproject.toml                   # Project configuration (uv)
├── .gitignore                       # Git ignore rules
├── .env.example                     # Environment template
│
├── README.md                        # Main documentation
├── CONTRIBUTING.md                  # Contribution guidelines
├── CHANGELOG.md                     # Version history
├── LICENSE                          # Apache 2.0 license
└── PROJECT_STRUCTURE.md            # This file
```

## Architecture Layers

### 1. Domain Layer (`src/watsonx_agent/domain/`)

**Purpose:** Core business logic and models, completely framework-agnostic.

**Key Components:**
- `models.py` - Pydantic V2 models for:
  - Framework enum (watsonx_sdk, langchain, langgraph, langflow, beeai)
  - WatsonxConfig (API credentials)
  - GenerationParams (model parameters)
  - Model (model metadata)
  - ModelResponse (generation results)

**Principles:**
- No external dependencies (except Pydantic)
- Immutable models (frozen=True)
- Comprehensive validation
- Type-safe with full type hints

### 2. Application Layer (`src/watsonx_agent/application/`)

**Purpose:** Orchestrates business workflows and use cases.

**Key Components:**
- `orchestrator.py` - FrameworkOrchestrator class
  - Coordinates execution across multiple frameworks
  - Manages framework selection
  - Handles async execution

**Responsibilities:**
- Framework-specific execution logic
- Prompt routing
- Response aggregation

### 3. Infrastructure Layer (`src/watsonx_agent/infrastructure/`)

**Purpose:** Handles external concerns and technical implementation details.

**Key Components:**

**config.py:**
- `Settings` - Pydantic Settings for configuration
- `get_settings()` - Cached settings loader
- Environment variable management

**logging.py:**
- `setup_logging()` - Configure structlog
- `get_logger()` - Get structured logger
- JSON and console formatters

**watsonx.py:**
- `WatsonxClient` - Async client for Watsonx API
- Connection pooling
- Retry logic
- Error handling

### 4. Presentation Layer (`src/watsonx_agent/presentation/`)

**Purpose:** User interface and interaction.

**Key Components:**

**cli.py:**
- Typer CLI application
- Commands: run, frameworks, config, init
- Interactive mode
- Argument parsing

**console.py:**
- Rich terminal utilities
- Styled output (banners, panels, tables)
- Progress bars
- Colored messages

## Design Patterns

### Dependency Injection
Settings and clients are injected into orchestrator:
```python
settings = get_settings()
orchestrator = FrameworkOrchestrator(settings)
```

### Repository Pattern
WatsonxClient abstracts API interactions:
```python
async with WatsonxClient(config) as client:
    response = await client.generate(prompt, model_id, params)
```

### Factory Pattern
Orchestrator creates framework-specific executors:
```python
if framework == Framework.LANGCHAIN:
    return await self._execute_langchain(...)
```

### Singleton Pattern
Settings are cached using `@lru_cache`:
```python
@lru_cache
def get_settings() -> Settings:
    return Settings()
```

## Data Flow

```
User Input (CLI)
    ↓
Presentation Layer (cli.py)
    ↓
Application Layer (orchestrator.py)
    ↓
Infrastructure Layer (watsonx.py)
    ↓
External API (Watsonx.ai)
    ↓
Infrastructure Layer (response parsing)
    ↓
Domain Layer (ModelResponse)
    ↓
Presentation Layer (console.py)
    ↓
User Output (Rich terminal)
```

## Technology Stack

### Core Dependencies
- **Python 3.11+** - Modern Python features
- **uv** - Ultra-fast package installer
- **Pydantic V2** - Data validation
- **Typer** - CLI framework
- **Rich** - Terminal formatting

### Framework Integrations
- **ibm-watsonx-ai** - Official SDK
- **langchain** - LLM framework
- **langgraph** - Graph workflows
- **langflow-base** - Visual flows
- **beeai-framework** - Multi-agent systems

### Development Tools
- **pytest** - Testing framework
- **pytest-asyncio** - Async testing
- **pytest-cov** - Coverage reporting
- **ruff** - Linting and formatting
- **mypy** - Type checking
- **structlog** - Structured logging

## Configuration Management

### Environment Variables

| Variable | Layer | Usage |
|----------|-------|-------|
| `WATSONX_APIKEY` | Infrastructure | API authentication |
| `WATSONX_URL` | Infrastructure | API endpoint |
| `PROJECT_ID` | Infrastructure | IBM Cloud project |
| `LOG_LEVEL` | Infrastructure | Logging verbosity |
| `LOG_FORMAT` | Infrastructure | Log output format |

### Settings Hierarchy
1. Environment variables
2. .env file
3. Default values in Settings class

## Testing Strategy

### Unit Tests (`tests/test_domain_models.py`)
- Test individual models
- Validation logic
- Edge cases

### Configuration Tests (`tests/test_config.py`)
- Settings loading
- Environment parsing
- Default values

### Integration Tests (`tests/test_orchestrator.py`)
- Framework execution
- End-to-end workflows
- API interactions (mocked)

## Build and Deployment

### Local Development
```bash
make dev-install  # Install with uv
make test         # Run tests
make audit        # Quality checks
```

### Docker Deployment
```bash
make docker-build  # Multi-stage build
make docker-run    # Run container
```

### Production Build
```bash
uv build          # Build wheel
uv publish        # Publish to PyPI
```

## Code Quality Standards

### Type Coverage
- 100% type hints on public APIs
- mypy strict mode enabled
- No `Any` types without justification

### Documentation
- Google-style docstrings
- All public functions documented
- Examples in docstrings

### Formatting
- Line length: 100 characters
- ruff for formatting
- Sorted imports (isort)

### Testing
- Minimum 80% code coverage
- All features must have tests
- Integration tests for critical paths

## Extension Points

### Adding a New Framework

1. **Add to Framework enum** (`domain/models.py`)
2. **Implement executor** (`application/orchestrator.py`)
3. **Add tests** (`tests/test_orchestrator.py`)
4. **Update documentation** (`README.md`)

### Adding a New Command

1. **Create command function** (`presentation/cli.py`)
2. **Decorate with @app.command()**
3. **Add Rich formatting** (`presentation/console.py`)
4. **Update help text**

### Adding a New Model

1. **Create Pydantic model** (`domain/models.py`)
2. **Add validation rules**
3. **Write tests** (`tests/test_domain_models.py`)
4. **Update type exports** (`domain/__init__.py`)

## Security Considerations

### Secrets Management
- API keys stored in SecretStr
- Never logged or printed
- .env file gitignored

### Container Security
- Non-root user
- Minimal base image
- No unnecessary packages

### Input Validation
- All inputs validated with Pydantic
- Type checking enforced
- Bounds checking on parameters

## Performance Optimization

### Async I/O
- All I/O operations are async
- Connection pooling in HTTP client
- Non-blocking API calls

### Caching
- Settings cached with @lru_cache
- Reuse HTTP connections
- Model metadata caching (future)

### Resource Management
- Context managers for cleanup
- Proper exception handling
- Graceful shutdown

---

## Quick Reference

### Import Paths
```python
# Domain
from watsonx_agent.domain.models import Framework, GenerationParams

# Application
from watsonx_agent.application.orchestrator import FrameworkOrchestrator

# Infrastructure
from watsonx_agent.infrastructure.config import get_settings
from watsonx_agent.infrastructure.logging import get_logger

# Presentation
from watsonx_agent.presentation.console import print_success
```

### Common Patterns
```python
# Get logger
logger = get_logger(__name__)

# Load settings
settings = get_settings()

# Create orchestrator
orchestrator = FrameworkOrchestrator(settings)

# Execute prompt
response = await orchestrator.execute(
    prompt="Your prompt",
    framework=Framework.LANGCHAIN,
)
```

---

**Author:** Ruslan Magana
**License:** Apache 2.0
**Version:** 2.0.0
