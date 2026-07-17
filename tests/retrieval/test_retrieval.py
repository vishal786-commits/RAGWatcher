"""Retrieval + reranking tests."""

from __future__ import annotations

import pytest

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import Chunk, RetrievedChunk
from ragwatcher.reranking.noop import NoopReranker
from ragwatcher.retrieval.dense import DenseRetriever
from ragwatcher.services.pinecone_service import PineconeService


def test_dense_retriever_scaffolded() -> None:
    # Provider/store are constructed lazily; retrieve is the placeholder.
    from ragwatcher.embeddings.openai_provider import OpenAIEmbeddingProvider

    retriever = DenseRetriever(OpenAIEmbeddingProvider(), PineconeService())
    with pytest.raises(NotImplementedYetError):
        retriever.retrieve("q", top_k=5)


def test_noop_reranker_preserves_order_and_truncates() -> None:
    reranker = NoopReranker()
    chunks = [
        RetrievedChunk(
            chunk=Chunk(id=f"c{i}", document_id="d", text="t", index=i),
            score=1.0,
            rank=i,
        )
        for i in range(5)
    ]
    result = reranker.rerank("q", chunks, top_n=3)
    assert len(result) == 3
    assert [rc.rank for rc in result] == [0, 1, 2]
