"""Search (retrieval-only) schemas."""

from __future__ import annotations

from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    """A raw retrieval query (no generation)."""

    query: str = Field(min_length=1, max_length=4000)
    top_k: int = Field(default=5, ge=1, le=50)


class SearchResult(BaseModel):
    """A single retrieved chunk with its score."""

    chunk_id: str
    document_id: str
    text: str
    score: float
    rank: int


class SearchResponse(BaseModel):
    """Ranked retrieval results for a query."""

    query: str
    results: list[SearchResult] = []
