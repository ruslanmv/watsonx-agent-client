<div align="center">

# 🚀 Watsonx Agent Client

### Enterprise-Grade Multi-Framework Orchestrator for IBM Watsonx.ai

*Break free from framework lock-in. One unified interface. Five powerful frameworks. Infinite possibilities.*

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Typed with: mypy](https://img.shields.io/badge/typed-mypy-blue.svg)](http://mypy-lang.org/)
[![Built with: uv](https://img.shields.io/badge/built%20with-uv-purple.svg)](https://github.com/astral-sh/uv)

[Quick Start](#-quick-start) • [Features](#-why-watsonx-agent-client) • [Documentation](#-documentation) • [Examples](#-usage-examples) • [Contributing](#-contributing)

</div>

---

## 🎯 The Why

**The Problem:** Modern AI development is fragmented. Want to use LangChain today, LangGraph tomorrow, and BeeAI next week? Each framework requires different setup, different APIs, different mental models. Your code becomes a graveyard of framework-specific hacks.

**The Solution:** Watsonx Agent Client provides a **single, elegant interface** to interact with IBM Watsonx.ai foundation models across **five major AI frameworks**. Write once, run anywhere. Switch frameworks with a single flag. Future-proof your AI applications.

This isn't just another wrapper. It's a **category-defining orchestrator** built with enterprise-grade architecture, async-first design, and production-ready patterns that developers actually want to use.

---

## ✨ Why Watsonx Agent Client?

### 🎨 Beautiful Developer Experience

```bash
# Interactive mode with stunning terminal UI
watsonx run --interactive

# One-liner execution
watsonx run --prompt "Explain quantum computing" --framework langchain

# Switch frameworks effortlessly
watsonx run --prompt "Build a TODO app" --framework langgraph
```

### 🏗️ Clean Architecture That Scales

- **Domain Layer** - Framework-agnostic business logic
- **Application Layer** - Orchestration and use cases
- **Infrastructure Layer** - Async clients, logging, config
- **Presentation Layer** - Beautiful CLI with Typer + Rich

### ⚡ Modern Tech Stack

| Technology | Purpose | Why It Matters |
|-----------|---------|----------------|
| **uv** | Dependency management | 10-100x faster than pip |
| **Pydantic V2** | Data validation | Type-safe, validated configs |
| **asyncio** | Async I/O | Non-blocking, high-performance |
| **Typer + Rich** | CLI framework | Gorgeous terminal UI |
| **structlog** | Structured logging | Production-ready JSON logs |
| **ruff** | Linting & formatting | 10-100x faster than Black |

### 🌐 Multi-Framework Support

Switch between frameworks with **zero code changes**:

1. **Watsonx SDK** - Direct API access, full control
2. **LangChain** - High-level composable chains
3. **LangGraph** - Stateful graph-based workflows
4. **Langflow** - Visual flow design
5. **BeeAI** - Production multi-agent systems

### 🔒 Enterprise-Ready

- ✅ 100% Type-hinted codebase
- ✅ Comprehensive test suite with pytest
- ✅ Google-style docstrings everywhere
- ✅ Async-first for high throughput
- ✅ Structured logging (JSON or console)
- ✅ Immutable configs with Pydantic
- ✅ Multi-stage Docker builds
- ✅ Security-hardened containers

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or 3.12
- IBM Watsonx.ai credentials ([Get them here](https://cloud.ibm.com/catalog/services/watsonx-ai))

### Installation

```bash
# Install uv (if not already installed)
pip install uv

# Clone the repository
git clone https://github.com/ruslanmv/watsonx-agent-client.git
cd watsonx-agent-client

# Install dependencies
make dev-install

# Initialize configuration
make init
```

### Configure Credentials

Edit the generated `.env` file:

```env
WATSONX_APIKEY=your-api-key-here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
PROJECT_ID=your-project-id-here
```

### Run Your First Query

```bash
# Interactive mode
watsonx run --interactive

# Single query
watsonx run --prompt "What is artificial intelligence?" --framework watsonx_sdk

# Advanced usage
watsonx run \
  --prompt "Write a Python function to calculate Fibonacci" \
  --framework langchain \
  --model ibm/granite-13b-chat-v2 \
  --temperature 0.8 \
  --max-tokens 500
```

---

## 📋 Usage Examples

### Example 1: Interactive Mode

```bash
$ watsonx run --interactive

╔══════════════════════════════════════════════════════════════╗
║    ╦ ╦┌─┐┌┬┐┌─┐┌─┐┌┐┌─┐ ┬  ╔═╗┌─┐┌─┐┌┬┐  ╔═╗┬  ┬┌─┐┌┐┌┌┬┐    ║
║    ║║║├─┤ │ └─┐│ │││┌┴┬┘  ╠═╣│ ┬├┤ │││  ║  │  │├┤ │││ │     ║
║    ╚╩╝┴ ┴ ┴ └─┘└─┘┘└┘ └─┘  ╩ ╩└─┘└─┘┴ ┴  ╚═╝┴─┘┴└─┘┘└┘ ┴     ║
║                                                                ║
║    Enterprise Multi-Framework Orchestrator for IBM Watsonx.ai ║
║    Version 2.0.0 | Author: Ruslan Magana | ruslanmv.com       ║
╚══════════════════════════════════════════════════════════════╝

ℹ Using framework: watsonx_sdk

Enter your prompt: Explain machine learning in simple terms

⠋ Generating with watsonx_sdk...

╭─── Response from watsonx_sdk ────────────────────────────────╮
│ Machine learning is a type of artificial intelligence that   │
│ enables computers to learn from data without being           │
│ explicitly programmed...                                     │
│                                                              │
│ Model: ibm/granite-13b-chat-v2                              │
╰──────────────────────────────────────────────────────────────╯

✓ Generation completed successfully
```

### Example 2: Compare Frameworks

```bash
# Test the same prompt across all frameworks
for framework in watsonx_sdk langchain langgraph langflow beeai; do
  watsonx run --prompt "What is the capital of France?" --framework $framework
done
```

### Example 3: Python API

```python
import asyncio
from watsonx_agent.application.orchestrator import FrameworkOrchestrator
from watsonx_agent.domain.models import Framework, GenerationParams
from watsonx_agent.infrastructure.config import get_settings

async def main():
    settings = get_settings()
    orchestrator = FrameworkOrchestrator(settings)

    params = GenerationParams(
        max_new_tokens=500,
        temperature=0.7,
    )

    response = await orchestrator.execute(
        prompt="Write a haiku about coding",
        framework=Framework.LANGCHAIN,
        params=params,
    )

    print(response.text)

asyncio.run(main())
```

### Example 4: Docker Deployment

```bash
# Build the image
make docker-build

# Run interactively
make docker-run

# Or with custom command
docker run -it --env-file .env watsonx-agent-client:latest \
  run --prompt "Hello, world!" --framework langgraph
```

---

## 🏗️ Project Structure

```
watsonx-agent-client/
├── src/watsonx_agent/
│   ├── domain/              # Business models (Pydantic V2)
│   │   └── models.py        # Framework, Model, Response models
│   ├── application/         # Use cases and orchestration
│   │   └── orchestrator.py  # Multi-framework executor
│   ├── infrastructure/      # External concerns
│   │   ├── config.py        # Settings with Pydantic Settings
│   │   ├── logging.py       # Structured logging (structlog)
│   │   └── watsonx.py       # Async Watsonx client
│   └── presentation/        # User interface
│       ├── cli.py           # Typer CLI application
│       └── console.py       # Rich terminal utilities
├── tests/                   # Comprehensive test suite
├── Makefile                 # Self-documenting dev commands
├── Dockerfile               # Multi-stage production build
├── pyproject.toml           # uv-based dependency management
└── README.md               # You are here!
```

---

## 🛠️ Development

### Available Commands

```bash
make help          # Show all available commands
make dev-install   # Install development dependencies
make test          # Run test suite with coverage
make lint          # Run ruff linter
make format        # Format code with ruff
make audit         # Run all quality checks
make docker-build  # Build Docker image
make clean         # Remove build artifacts
```

### Testing

```bash
# All tests
make test

# Unit tests only
make test-unit

# Integration tests (requires credentials)
make test-integration

# Generate coverage report
make test  # Coverage report auto-generated
```

### Code Quality

This project maintains **exceptional code quality**:

- **100% type coverage** with mypy strict mode
- **Google-style docstrings** on every public API
- **Ruff** for blazing-fast linting and formatting
- **Pre-commit hooks** for automated quality checks

---

## 📚 Documentation

### Configuration Options

All configuration is done via environment variables or `.env` file:

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `WATSONX_APIKEY` | Yes | - | IBM Cloud API key |
| `WATSONX_URL` | No | us-south endpoint | Watsonx API URL |
| `PROJECT_ID` | Yes | - | IBM Cloud project ID |
| `LOG_LEVEL` | No | INFO | Logging level |
| `LOG_FORMAT` | No | console | json or console |

### CLI Commands

```bash
# Main run command
watsonx run [OPTIONS]

  --prompt, -p          Input prompt
  --framework, -f       Framework to use (default: watsonx_sdk)
  --model, -m          Model ID
  --temperature, -t    Sampling temperature (0.0-2.0)
  --max-tokens         Maximum tokens to generate
  --interactive, -i    Interactive mode

# Show available frameworks
watsonx frameworks

# Display current configuration
watsonx config

# Initialize .env file
watsonx init

# Show version
watsonx --version
```

---

## 🎯 Supported Models

Watsonx Agent Client supports **40+ foundation models** including:

### IBM Granite Models
- `ibm/granite-13b-chat-v2`
- `ibm/granite-13b-instruct-v2`
- `ibm/granite-34b-code-instruct`
- `ibm/granite-guardian-3-8b`

### Meta Llama Models
- `meta-llama/llama-3-3-70b-instruct`
- `meta-llama/llama-3-2-90b-vision-instruct`
- `meta-llama/llama-3-1-70b-instruct`

### Mistral AI
- `mistralai/mistral-large`
- `mistralai/mixtral-8x7b-instruct-v01`

And many more! See [models.json](models.json) for the complete list.

---

## 🤝 Contributing

We welcome contributions! Whether it's:

- 🐛 Bug reports
- 💡 Feature suggestions
- 📖 Documentation improvements
- 🔧 Code contributions

Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Quick Contribution Setup

```bash
# Fork and clone
git clone https://github.com/YOUR-USERNAME/watsonx-agent-client.git
cd watsonx-agent-client

# Setup development environment
make dev

# Create feature branch
git checkout -b feature/amazing-feature

# Make changes and test
make audit
make test

# Commit and push
git commit -m "feat: add amazing feature"
git push origin feature/amazing-feature
```

---

## 📄 License

This project is licensed under the **Apache License 2.0** - see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Ruslan Magana**

- Website: [ruslanmv.com](https://ruslanmv.com)
- GitHub: [@ruslanmv](https://github.com/ruslanmv)

---

## 🙏 Acknowledgments

- IBM Watsonx.ai team for the powerful foundation models
- The amazing open-source community
- All contributors who make this project better

---

## ⭐ Show Your Support

If this project helped you, please consider:

- ⭐ **Starring** this repository
- 🍴 **Forking** it for your own projects
- 📢 **Sharing** it with your network
- 💬 **Contributing** improvements

---

<div align="center">

**Built with ❤️ by developers, for developers**

*Breaking down framework barriers, one abstraction at a time*

[⬆ Back to Top](#-watsonx-agent-client)

</div>
