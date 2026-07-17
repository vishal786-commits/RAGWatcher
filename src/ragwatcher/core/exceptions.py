"""Domain exception hierarchy and FastAPI exception handlers."""

from __future__ import annotations

from typing import TYPE_CHECKING

from fastapi import Request, status
from fastapi.responses import JSONResponse

if TYPE_CHECKING:
    from fastapi import FastAPI


class RAGWatcherError(Exception):
    """Base class for all application-specific errors."""

    status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
    error_code: str = "ragwatcher_error"

    def __init__(self, message: str | None = None) -> None:
        super().__init__(message or self.__doc__ or self.error_code)
        self.message = message or (self.__doc__ or self.error_code)


class ConfigurationError(RAGWatcherError):
    """The application is misconfigured."""

    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    error_code = "configuration_error"


class NotImplementedYetError(RAGWatcherError):
    """This capability is scaffolded but not implemented yet."""

    status_code = status.HTTP_501_NOT_IMPLEMENTED
    error_code = "not_implemented_yet"


class DocumentNotFoundError(RAGWatcherError):
    """The requested document does not exist."""

    status_code = status.HTTP_404_NOT_FOUND
    error_code = "document_not_found"


class IngestionError(RAGWatcherError):
    """A document could not be parsed or ingested."""

    status_code = 422
    error_code = "ingestion_error"


class RetrievalError(RAGWatcherError):
    """Retrieval failed."""

    status_code = status.HTTP_502_BAD_GATEWAY
    error_code = "retrieval_error"


class GenerationError(RAGWatcherError):
    """Answer generation failed."""

    status_code = status.HTTP_502_BAD_GATEWAY
    error_code = "generation_error"


async def _handle_ragwatcher_error(_request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, RAGWatcherError)  # narrowed by registration
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": {"code": exc.error_code, "message": exc.message}},
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Attach domain exception handlers to a FastAPI application."""
    app.add_exception_handler(RAGWatcherError, _handle_ragwatcher_error)
