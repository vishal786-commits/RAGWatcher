"""Cross-encoder reranker (placeholder)."""

from __future__ import annotations

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import RetrievedChunk
from ragwatcher.logging import get_logger
from ragwatcher.reranking.base import BaseReranker

logger = get_logger(__name__)


class CrossEncoderReranker(BaseReranker):
    """Scores (query, chunk) pairs with a cross-encoder and reorders.

    TODO: score each pair, sort by score, and return the ``top_n``.
    """

    def __init__(self, model: str = "cross-encoder/ms-marco-MiniLM-L-6-v2") -> None:
        self._model = model

    def rerank(self, query: str, chunks: list[RetrievedChunk], top_n: int) -> list[RetrievedChunk]:
        raise NotImplementedYetError(
            "CrossEncoderReranker.rerank is scaffolded but not implemented yet."
        )
