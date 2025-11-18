# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2025-01-18

### 🎉 Major Release - Complete Architecture Redesign

This is a complete reimagining of the Watsonx Agent Client as an enterprise-grade, production-ready application.

### Added

#### Architecture
- **Clean Architecture** implementation with proper separation of concerns
  - Domain layer for business models
  - Application layer for use cases and orchestration
  - Infrastructure layer for external concerns
  - Presentation layer for CLI interface

#### Developer Experience
- **Beautiful CLI** using Typer and Rich
  - Colored output and progress bars
  - Interactive mode for continuous prompting
  - Comprehensive command suite
- **Self-documenting Makefile** with 20+ development commands
- **Fast dependency management** using `uv` (10-100x faster than pip)

#### Code Quality
- **100% Type Hints** with mypy strict mode
- **Google-style docstrings** on all public APIs
- **Ruff integration** for linting and formatting
- **Pydantic V2** for data validation and settings
- **Async-first architecture** for high performance

#### Infrastructure
- **Multi-stage Dockerfile** optimized for production
  - Minimal image size
  - Non-root user for security
  - Health checks
- **Structured logging** with structlog (JSON and console formats)
- **Comprehensive test suite** with pytest
  - Unit tests
  - Integration tests
  - Async test support

#### Documentation
- **Marketing-grade README** with badges and examples
- **CONTRIBUTING.md** with detailed guidelines
- **Apache 2.0 LICENSE**
- **CHANGELOG** (this file!)

#### Features
- **Multi-framework orchestrator** supporting:
  - Watsonx SDK
  - LangChain
  - LangGraph
  - Langflow
  - BeeAI
- **Environment-based configuration** with Pydantic Settings
- **Error handling** with custom exceptions and logging
- **Configuration management** with validation

### Changed
- **Complete project restructure** from flat to Clean Architecture
- **Dependency management** migrated from pip to uv
- **Configuration** now uses Pydantic Settings V2
- **Testing** completely rewritten with modern patterns

### Deprecated
- Old shell-based installation scripts (replaced by Makefile)
- Multiple requirements files (consolidated into pyproject.toml)
- Flask web interface (replaced by CLI)

### Removed
- Legacy virtual environment setup scripts
- Flask-based web UI
- Old example files (consolidated into orchestrator)

## [1.0.0] - 2025-01-06

### Added
- Initial release
- Basic framework examples
- Shell-based installation
- Flask web interface
- Multiple virtual environments for each framework

---

## Version Upgrade Guide

### Upgrading from 1.x to 2.0

#### Installation
**Old:**
```bash
bash install.sh
source .venv/bin/activate
```

**New:**
```bash
make dev-install
```

#### Running Examples
**Old:**
```bash
python examples/langchain_example.py
```

**New:**
```bash
watsonx run --framework langchain --prompt "Your prompt"
```

#### Configuration
**Old:**
```env
IBM_CLOUD_API_KEY=...
IBM_CLOUD_URL=...
IBM_CLOUD_PROJECT_ID=...
```

**New:**
```env
WATSONX_APIKEY=...
WATSONX_URL=...
PROJECT_ID=...
```

---

## Roadmap

### Planned for 2.1.0
- [ ] Web UI dashboard (optional)
- [ ] Model caching for faster responses
- [ ] Batch processing support
- [ ] More framework integrations
- [ ] Streaming responses
- [ ] RAG (Retrieval Augmented Generation) examples

### Planned for 2.2.0
- [ ] Plugin system for custom frameworks
- [ ] Performance benchmarking tools
- [ ] Cloud deployment templates (AWS, Azure, GCP)
- [ ] OpenTelemetry integration
- [ ] Prometheus metrics

### Community Requests
- [ ] Support for other LLM providers
- [ ] Multi-language support (Java, Go clients)
- [ ] GraphQL API
- [ ] gRPC interface

---

[2.0.0]: https://github.com/ruslanmv/watsonx-agent-client/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/ruslanmv/watsonx-agent-client/releases/tag/v1.0.0
