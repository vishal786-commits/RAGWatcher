"""Pydantic v2 request/response schemas — the API's external contract.

These are distinct from ORM models (:mod:`ragwatcher.models`) and internal value
objects (:mod:`ragwatcher.core.types`) so the wire format can evolve independently.
"""

from __future__ import annotations

from ragwatcher.schemas.chat import ChatRequest, ChatResponse, Citation
from ragwatcher.schemas.common import ErrorResponse, Page, PlaceholderResponse
from ragwatcher.schemas.documents import DocumentSchema, UploadResponse
from ragwatcher.schemas.health import HealthResponse
from ragwatcher.schemas.search import SearchRequest, SearchResponse, SearchResult

__all__ = [
    "ChatRequest",
    "ChatResponse",
    "Citation",
    "DocumentSchema",
    "ErrorResponse",
    "HealthResponse",
    "Page",
    "PlaceholderResponse",
    "SearchRequest",
    "SearchResponse",
    "SearchResult",
    "UploadResponse",
]
