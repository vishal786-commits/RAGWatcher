"""PineconeService tests — mock the LangChain vector store (no network)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import pytest

from ragwatcher.core.types import Chunk, Vector
from ragwatcher.services.pinecone_service import PineconeService


@dataclass
class _FakeDoc:
    page_content: str
    metadata: dict[str, Any]
    id: str | None = None


@dataclass
class _FakeVectorStore:
    added: dict[str, Any] = field(default_factory=dict)

    def add_texts(
        self,
        texts: list[str],
        metadatas: list[dict[str, Any]],
        ids: list[str],
    ) -> list[str]:
        self.added = {"texts": texts, "metadatas": metadatas, "ids": ids}
        return ids

    def similarity_search_by_vector_with_score(
        self, vector: Vector, k: int
    ) -> list[tuple[_FakeDoc, float]]:
        doc = _FakeDoc(
            page_content="hit text",
            metadata={"chunk_id": "c1", "document_id": "d1", "chunk_index": 3},
        )
        return [(doc, 0.75)]


def _service(store: _FakeVectorStore) -> PineconeService:
    service = PineconeService(index_name="test-index")
    service._store = store  # type: ignore[attr-defined]  # bypass lazy construction
    return service


def test_upsert_maps_chunks_to_texts_and_metadata() -> None:
    store = _FakeVectorStore()
    service = _service(store)

    chunks = [
        Chunk(id="c1", document_id="d1", text="alpha", index=0, metadata={"source": "f.pdf"}),
        Chunk(id="c2", document_id="d1", text="beta", index=1, metadata={"source": "f.pdf"}),
    ]
    written = service.upsert(chunks)

    assert written == 2
    assert store.added["ids"] == ["c1", "c2"]
    assert store.added["texts"] == ["alpha", "beta"]
    assert store.added["metadatas"][0]["document_id"] == "d1"
    assert store.added["metadatas"][0]["chunk_index"] == 0


def test_upsert_empty_is_noop() -> None:
    store = _FakeVectorStore()
    assert _service(store).upsert([]) == 0
    assert store.added == {}


def test_query_maps_results_to_retrieved_chunks() -> None:
    service = _service(_FakeVectorStore())

    results = service.query([0.1, 0.2], top_k=5)

    assert len(results) == 1
    rc = results[0]
    assert rc.chunk.id == "c1"
    assert rc.chunk.document_id == "d1"
    assert rc.chunk.text == "hit text"
    assert rc.chunk.index == 3
    assert rc.score == pytest.approx(0.75)
    assert rc.rank == 0
