# Multi-stage Dockerfile for production-ready deployment
# Optimized for minimal size and maximum security

# ============================================================================
# Stage 1: Builder - Install dependencies and build application
# ============================================================================
FROM python:3.11-slim as builder

# Install uv for fast dependency resolution
RUN pip install --no-cache-dir uv

# Set working directory
WORKDIR /build

# Copy dependency files
COPY pyproject.toml ./
COPY README.md ./
COPY LICENSE ./

# Copy source code
COPY src/ ./src/

# Install dependencies to a virtual environment
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy
RUN uv venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Install the application and dependencies
RUN uv pip install --no-cache .

# ============================================================================
# Stage 2: Runtime - Minimal production image
# ============================================================================
FROM python:3.11-slim

# Add metadata labels
LABEL maintainer="Ruslan Magana <contact@ruslanmv.com>"
LABEL description="Enterprise-grade multi-framework orchestrator for IBM Watsonx.ai"
LABEL version="2.0.0"

# Create non-root user for security
RUN useradd -m -u 1000 -s /bin/bash watsonx && \
    mkdir -p /app && \
    chown -R watsonx:watsonx /app

# Set working directory
WORKDIR /app

# Copy virtual environment from builder
COPY --from=builder --chown=watsonx:watsonx /opt/venv /opt/venv

# Copy source code
COPY --chown=watsonx:watsonx src/ ./src/

# Set environment variables
ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Switch to non-root user
USER watsonx

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import sys; sys.exit(0)" || exit 1

# Default command
ENTRYPOINT ["watsonx"]
CMD ["run", "--interactive"]

# ============================================================================
# Build Instructions:
# docker build -t watsonx-agent-client:latest .
#
# Run Instructions:
# docker run -it --env-file .env watsonx-agent-client:latest
#
# Or with specific command:
# docker run -it --env-file .env watsonx-agent-client:latest run --prompt "Hello" --framework langchain
# ============================================================================
