"""Retrieval + reranking tests."""

from __future__ import annotations

from ragwatcher.core.types import Chunk, RetrievedChunk, Vector
from ragwatcher.reranking.noop import NoopReranker
from ragwatcher.retrieval.dense import DenseRetriever


class _FakeEmbedder:
    @property
    def dimension(self) -> int:
        return 3

    def embed_texts(self, texts: list[str]) -> list[Vector]:
        return [[0.0, 0.0, 0.0] for _ in texts]

    def embed_query(self, text: str) -> Vector:
        return [0.1, 0.2, 0.3]


class _FakeStore:
    def __init__(self) -> None:
        self.received: tuple[Vector, int] | None = None

    def upsert(self, chunks: list[Chunk]) -> int:
        return len(chunks)

    def query(self, vector: Vector, top_k: int) -> list[RetrievedChunk]:
        self.received = (vector, top_k)
        return [
            RetrievedChunk(
                chunk=Chunk(id="c1", document_id="d1", text="hit", index=0),
                score=0.9,
                rank=0,
            )
        ]


def test_dense_retriever_embeds_then_queries() -> None:
    store = _FakeStore()
    retriever = DenseRetriever(_FakeEmbedder(), store)

    results = retriever.retrieve("q", top_k=5)

    assert store.received == ([0.1, 0.2, 0.3], 5)
    assert [rc.chunk.id for rc in results] == ["c1"]
    assert results[0].score == 0.9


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
