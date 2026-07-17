"""Shared schema building blocks."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ErrorBody(BaseModel):
    """Machine-readable error detail."""

    code: str
    message: str


class ErrorResponse(BaseModel):
    """Standard error envelope."""

    error: ErrorBody


class PlaceholderResponse(BaseModel):
    """Returned by endpoints that are scaffolded but not implemented yet."""

    status: str = "not_implemented"
    detail: str = Field(default="This endpoint is scaffolded and will be implemented soon.")


class Page[T](BaseModel):
    """A generic paginated collection."""

    items: list[T]
    total: int = 0
    limit: int = 100
    offset: int = 0
