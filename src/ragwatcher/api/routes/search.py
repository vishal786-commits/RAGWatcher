"""Search endpoint — retrieval only (no generation)."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends

from ragwatcher.core.dependencies import get_retriever
from ragwatcher.retrieval.dense import DenseRetriever
from ragwatcher.schemas.search import SearchRequest, SearchResponse, SearchResult

router = APIRouter(prefix="/search", tags=["search"])


@router.post("", response_model=SearchResponse, summary="Retrieve relevant chunks")
def search(
    payload: SearchRequest,
    retriever: Annotated[DenseRetriever, Depends(get_retriever)],
) -> SearchResponse:
    """Return ranked chunks for a query without generating an answer."""
    retrieved = retriever.retrieve(payload.query, payload.top_k)
    results = [
        SearchResult(
            chunk_id=rc.chunk.id,
            document_id=rc.chunk.document_id,
            text=rc.chunk.text,
            score=rc.score,
            rank=rc.rank,
        )
        for rc in retrieved
    ]
    return SearchResponse(query=payload.query, results=results)
