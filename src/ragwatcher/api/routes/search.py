"""Search endpoint — retrieval only (no generation)."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends

from ragwatcher.core.dependencies import get_chat_service
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.schemas.search import SearchRequest, SearchResponse
from ragwatcher.services.chat_service import ChatService

router = APIRouter(prefix="/search", tags=["search"])


@router.post("", response_model=SearchResponse, summary="Retrieve relevant chunks")
def search(
    payload: SearchRequest,
    _service: Annotated[ChatService, Depends(get_chat_service)],
) -> SearchResponse:
    """Return ranked chunks for a query without generating an answer.

    TODO: run the retriever and map results to :class:`SearchResult`.
    """
    raise NotImplementedYetError("Search retrieval is scaffolded but not implemented yet.")
