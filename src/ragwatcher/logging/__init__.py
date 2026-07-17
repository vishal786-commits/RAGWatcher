"""Structured logging package (structlog-based).

Usage::

    from ragwatcher.logging import get_logger

    logger = get_logger(__name__)
    logger.info("document_ingested", document_id=doc.id, chunks=42)
"""

from __future__ import annotations

from ragwatcher.logging.config import configure_logging, get_logger
from ragwatcher.logging.middleware import RequestContextMiddleware

__all__ = ["RequestContextMiddleware", "configure_logging", "get_logger"]
