"""No-op reranker — a working default that preserves retrieval order."""

from __future__ import annotations

from dataclasses import replace

from ragwatcher.core.types import RetrievedChunk
from ragwatcher.reranking.base import BaseReranker


class NoopReranker(BaseReranker):
    """Returns the first ``top_n`` chunks unchanged (identity reranker).

    Fully functional so the pipeline has a sensible default before a real
    cross-encoder is wired in.
    """

    def rerank(self, query: str, chunks: list[RetrievedChunk], top_n: int) -> list[RetrievedChunk]:
        selected = chunks[:top_n]
        return [replace(rc, rank=i) for i, rc in enumerate(selected)]
