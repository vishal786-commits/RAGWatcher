"""structlog configuration and logger factory.

Renders human-friendly console output in development and machine-parseable JSON
in production (selected via ``RAGWATCHER_LOG_FORMAT``). A bound ``request_id`` is
added to every log line inside a request via
:class:`ragwatcher.logging.middleware.RequestContextMiddleware`.
"""

from __future__ import annotations

import logging
import sys
from typing import Any

import structlog

from ragwatcher.config.settings import LogFormat, LogLevel, get_settings

_configured = False


def configure_logging(
    *,
    level: LogLevel | None = None,
    log_format: LogFormat | None = None,
) -> None:
    """Configure structlog + stdlib logging once for the whole process.

    Safe to call multiple times; only the first call takes effect unless the
    module-level guard is reset (useful in tests).
    """
    global _configured
    if _configured:
        return

    settings = get_settings()
    resolved_level = level or settings.log_level
    resolved_format = log_format or settings.log_format

    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, resolved_level),
    )

    shared_processors: list[structlog.typing.Processor] = [
        structlog.contextvars.merge_contextvars,
        structlog.processors.add_log_level,
        structlog.processors.StackInfoRenderer(),
        structlog.processors.TimeStamper(fmt="iso", utc=True),
    ]

    renderer: structlog.typing.Processor = (
        structlog.processors.JSONRenderer()
        if resolved_format == "json"
        else structlog.dev.ConsoleRenderer(colors=sys.stdout.isatty())
    )

    structlog.configure(
        processors=[*shared_processors, renderer],
        wrapper_class=structlog.make_filtering_bound_logger(getattr(logging, resolved_level)),
        logger_factory=structlog.PrintLoggerFactory(),
        cache_logger_on_first_use=True,
    )
    _configured = True


def get_logger(name: str | None = None, **initial_values: Any) -> structlog.stdlib.BoundLogger:
    """Return a bound structlog logger, configuring logging on first use."""
    if not _configured:
        configure_logging()
    logger: structlog.stdlib.BoundLogger = structlog.get_logger(name)
    if initial_values:
        logger = logger.bind(**initial_values)
    return logger
