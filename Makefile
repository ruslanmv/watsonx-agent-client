.PHONY: help install dev-install update clean test audit lint format start interactive docker-build docker-run

# Self-documenting Makefile
help: ## Display this help message
	@echo "╔══════════════════════════════════════════════════════════════╗"
	@echo "║       Watsonx Agent Client - Development Commands           ║"
	@echo "╚══════════════════════════════════════════════════════════════╝"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'
	@echo ""

# Installation targets
install: ## Install production dependencies using uv
	@echo "📦 Installing production dependencies..."
	uv pip install -e .
	@echo "✓ Installation complete!"

dev-install: ## Install development dependencies using uv
	@echo "📦 Installing development dependencies..."
	uv pip install -e ".[dev]"
	@echo "✓ Development installation complete!"

all-install: ## Install all dependencies (including optional)
	@echo "📦 Installing all dependencies..."
	uv pip install -e ".[dev,all]"
	@echo "✓ Full installation complete!"

update: ## Update all dependencies to latest versions
	@echo "🔄 Updating dependencies..."
	uv pip install --upgrade -e ".[dev,all]"
	@echo "✓ Dependencies updated!"

# Development targets
start: ## Start the CLI in interactive mode
	@echo "🚀 Starting Watsonx Agent Client..."
	uv run watsonx run --interactive

run-example: ## Run a quick example
	@echo "🧪 Running example..."
	uv run watsonx run --prompt "What is artificial intelligence?" --framework watsonx_sdk

init: ## Initialize .env configuration file
	@echo "⚙️ Initializing configuration..."
	uv run watsonx init

# Code quality targets
lint: ## Run ruff linter
	@echo "🔍 Running linter..."
	uv run ruff check src/ tests/
	@echo "✓ Linting complete!"

format: ## Format code with ruff
	@echo "✨ Formatting code..."
	uv run ruff format src/ tests/
	uv run ruff check --fix src/ tests/
	@echo "✓ Formatting complete!"

type-check: ## Run mypy type checker
	@echo "🔎 Running type checker..."
	uv run mypy src/
	@echo "✓ Type checking complete!"

audit: lint type-check ## Run all code quality checks
	@echo "✅ All audits passed!"

# Testing targets
test: ## Run pytest with coverage
	@echo "🧪 Running tests..."
	uv run pytest tests/ -v --cov=src/watsonx_agent --cov-report=term-missing
	@echo "✓ Tests complete!"

test-unit: ## Run unit tests only
	@echo "🧪 Running unit tests..."
	uv run pytest tests/ -v -m unit
	@echo "✓ Unit tests complete!"

test-integration: ## Run integration tests only
	@echo "🧪 Running integration tests..."
	uv run pytest tests/ -v -m integration
	@echo "✓ Integration tests complete!"

test-watch: ## Run tests in watch mode
	@echo "👀 Running tests in watch mode..."
	uv run pytest-watch tests/ -v

# Docker targets
docker-build: ## Build Docker image
	@echo "🐳 Building Docker image..."
	docker build -t watsonx-agent-client:latest .
	@echo "✓ Docker image built!"

docker-run: ## Run Docker container
	@echo "🐳 Running Docker container..."
	docker run -it --env-file .env watsonx-agent-client:latest
	@echo "✓ Docker container started!"

docker-shell: ## Open shell in Docker container
	@echo "🐳 Opening shell in container..."
	docker run -it --env-file .env --entrypoint /bin/bash watsonx-agent-client:latest

# Cleanup targets
clean: ## Remove build artifacts and cache
	@echo "🧹 Cleaning build artifacts..."
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache/
	rm -rf .ruff_cache/
	rm -rf .mypy_cache/
	rm -rf htmlcov/
	rm -rf .coverage
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	@echo "✓ Cleanup complete!"

clean-all: clean ## Remove all generated files including .env
	@echo "🧹 Deep cleaning..."
	rm -rf .venv/
	rm -f .env
	@echo "✓ Deep cleanup complete!"

# Build targets
build: clean ## Build distribution packages
	@echo "📦 Building distribution packages..."
	uv build
	@echo "✓ Build complete!"

publish: build ## Publish to PyPI (requires credentials)
	@echo "📤 Publishing to PyPI..."
	uv publish
	@echo "✓ Published successfully!"

# Pre-commit targets
pre-commit-install: ## Install pre-commit hooks
	@echo "🔧 Installing pre-commit hooks..."
	uv run pre-commit install
	@echo "✓ Pre-commit hooks installed!"

pre-commit-run: ## Run pre-commit on all files
	@echo "🔧 Running pre-commit hooks..."
	uv run pre-commit run --all-files
	@echo "✓ Pre-commit complete!"

# Documentation targets
docs: ## Generate documentation
	@echo "📚 Generating documentation..."
	@echo "Documentation generation not yet implemented"

# Development workflow
dev: dev-install pre-commit-install ## Setup complete development environment
	@echo "🎉 Development environment ready!"
	@echo "Run 'make start' to launch the application"

# CI/CD workflow
ci: audit test ## Run full CI pipeline
	@echo "✅ CI pipeline complete!"

# Default target
.DEFAULT_GOAL := help
