"""IngestionService tests — mock parsing/embedding/storage, assert persistence."""

from __future__ import annotations

from pathlib import Path

import pytest

from ragwatcher.core.types import Chunk, Document
from ragwatcher.repositories.chunk import ChunkRepository
from ragwatcher.repositories.document import DocumentRepository
from ragwatcher.services.ingestion_service import IngestionService


class _FakeParser:
    def __init__(self, documents: dict[str, Document]) -> None:
        self._documents = documents

    def discover(self) -> list[Path]:
        return [Path(name) for name in self._documents]

    def parse(self, path: Path) -> Document:
        return self._documents[path.name]


class _FakeChunkService:
    def chunk_document(self, document: Document) -> list[Chunk]:
        return [
            Chunk(
                id=f"{document.id}-{i}",
                document_id=document.id,
                text=f"chunk {i}",
                index=i,
                metadata={"source": document.filename, "token_count": 3},
            )
            for i in range(2)
        ]

    def generate_metadata(self, chunk: Chunk) -> dict[str, object]:
        return {"document_id": chunk.document_id, "chunk_index": chunk.index}


class _FakeVectorStore:
    def __init__(self) -> None:
        self.index_dimension: int | None = None
        self.upserted: list[Chunk] = []

    def ensure_index(self, dimension: int) -> None:
        self.index_dimension = dimension

    def upsert(self, chunks: list[Chunk]) -> int:
        self.upserted.extend(chunks)
        return len(chunks)


class _FakeEmbeddings:
    @property
    def dimension(self) -> int:
        return 1536


@pytest.fixture
def _tables() -> None:
    from ragwatcher.database.engine import create_all

    create_all()


def _service(documents: dict[str, Document], store: _FakeVectorStore) -> IngestionService:
    return IngestionService(
        parser=_FakeParser(documents),  # type: ignore[arg-type]
        chunk_service=_FakeChunkService(),  # type: ignore[arg-type]
        vector_store=store,  # type: ignore[arg-type]
        embeddings=_FakeEmbeddings(),  # type: ignore[arg-type]
    )


def test_ingest_all_persists_documents_and_chunks(_tables: None) -> None:
    from ragwatcher.database.engine import get_session_factory

    documents = {
        "policy.pdf": Document(
            id="doc-1", filename="policy.pdf", content="body", metadata={"page_count": 4}
        )
    }
    store = _FakeVectorStore()
    summary = _service(documents, store).ingest_all()

    assert summary.discovered == 1
    assert summary.ingested == 1
    assert summary.chunks == 2
    assert store.index_dimension == 1536
    assert len(store.upserted) == 2

    session = get_session_factory()()
    try:
        doc = DocumentRepository(session).get("doc-1")
        assert doc is not None
        assert doc.status == "completed"
        assert doc.chunk_count == 2
        assert doc.page_count == 4
        assert len(ChunkRepository(session).list_for_document("doc-1")) == 2
    finally:
        session.close()


def test_ingest_is_idempotent_on_unchanged_content(_tables: None) -> None:
    documents = {
        "same.pdf": Document(id="doc-2", filename="same.pdf", content="identical", metadata={})
    }
    store = _FakeVectorStore()
    service = _service(documents, store)

    first = service.ingest_all()
    assert first.ingested == 1

    # Second run over identical content is skipped (no re-upsert).
    second_store = _FakeVectorStore()
    second = _service(documents, second_store).ingest_all()
    assert second.ingested == 0
    assert second.skipped == 1
    assert second_store.upserted == []
