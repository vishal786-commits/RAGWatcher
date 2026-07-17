# syntax=docker/dockerfile:1

# ---- Base image with uv -----------------------------------------------------
FROM python:3.13-slim AS base

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

# uv: fast, reproducible dependency management.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# ---- Dependencies (cached layer) --------------------------------------------
# Copy only what's needed to resolve deps first for better layer caching.
COPY pyproject.toml README.md ./
COPY src ./src
RUN uv sync --no-dev

# ---- Application ------------------------------------------------------------
COPY frontend ./frontend
COPY scripts ./scripts

EXPOSE 8000

# Run the ASGI server via the application factory.
CMD ["uv", "run", "uvicorn", "ragwatcher.app:create_app", "--factory", \
     "--host", "0.0.0.0", "--port", "8000"]
