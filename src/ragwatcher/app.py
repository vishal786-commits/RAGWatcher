"""FastAPI application factory.

Assembles the modular pieces — routers, middleware, exception handlers, static
frontend — into an ASGI app. Deliberately thin: all behaviour lives in the
packages it wires together.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from ragwatcher import __version__
from ragwatcher.api.router import api_router
from ragwatcher.api.routes import health
from ragwatcher.config.settings import get_settings
from ragwatcher.core.exceptions import register_exception_handlers
from ragwatcher.database.engine import create_all
from ragwatcher.logging import configure_logging, get_logger
from ragwatcher.logging.middleware import RequestContextMiddleware

logger = get_logger(__name__)

_FRONTEND_DIR = Path(__file__).resolve().parents[2] / "frontend"


@asynccontextmanager
async def _lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Application startup/shutdown lifecycle."""
    settings = get_settings()
    logger.info("app_startup", environment=settings.environment, version=__version__)
    # Dev convenience: ensure tables exist. Use Alembic migrations in production.
    if not settings.is_production:
        create_all()
    yield
    logger.info("app_shutdown")


def create_app() -> FastAPI:
    """Build and return the configured FastAPI application."""
    settings = get_settings()
    configure_logging()

    app = FastAPI(
        title=settings.app_name,
        version=__version__,
        summary="Enterprise Knowledge Retrieval Platform — production RAG infrastructure.",
        lifespan=_lifespan,
    )

    # Observability + error handling.
    app.add_middleware(RequestContextMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    register_exception_handlers(app)

    # Routers: top-level health probe + the full /api surface.
    app.include_router(health.router)
    app.include_router(api_router)

    # Static frontend (mounted last so API routes take precedence).
    if _FRONTEND_DIR.is_dir():
        app.mount("/", StaticFiles(directory=str(_FRONTEND_DIR), html=True), name="frontend")
    else:  # pragma: no cover - frontend always present in this repo
        logger.warning("frontend_missing", path=str(_FRONTEND_DIR))

    return app


app = create_app()
