"""IngestionService — the ingestion-time pipeline.

Ties the ingestion stages together for the whole corpus or a single file:

    discover/parse -> chunk -> ensure index -> upsert vectors -> persist rows

Document and chunk metadata are persisted to the relational store (SQLite by
default) via the repositories, while the vectors themselves live in Pinecone.
Ingestion is idempotent per file: a document whose content hash is unchanged since
a previous run is skipped.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from pathlib import Path

from ragwatcher.core.types import Chunk, Document
from ragwatcher.database.session import session_scope
from ragwatcher.embeddings.openai_provider import OpenAIEmbeddingProvider
from ragwatcher.logging import get_logger
from ragwatcher.models.chunk import Chunk as ChunkRow
from ragwatcher.models.document import Document as DocumentRow
from ragwatcher.repositories.chunk import ChunkRepository
from ragwatcher.repositories.document import DocumentRepository
from ragwatcher.services.chunk_service import ChunkService
from ragwatcher.services.document_parser import DocumentParser
from ragwatcher.services.pinecone_service import PineconeService


@dataclass(frozen=True, slots=True)
class IngestionResult:
    """Outcome of ingesting a single document."""

    document_id: str
    filename: str
    chunk_count: int
    skipped: bool = False


@dataclass(slots=True)
class IngestionSummary:
    """Aggregate outcome of an ingestion run."""

    discovered: int = 0
    ingested: int = 0
    skipped: int = 0
    chunks: int = 0
    results: list[IngestionResult] = field(default_factory=list)


def _content_hash(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


class IngestionService:
    """Runs the ingestion pipeline for the corpus or individual files."""

    def __init__(
        self,
        parser: DocumentParser | None = None,
        chunk_service: ChunkService | None = None,
        vector_store: PineconeService | None = None,
        embeddings: OpenAIEmbeddingProvider | None = None,
    ) -> None:
        self._embeddings = embeddings or OpenAIEmbeddingProvider()
        self._parser = parser or DocumentParser()
        self._chunk_service = chunk_service or ChunkService()
        self._vector_store = vector_store or PineconeService(embeddings=self._embeddings)
        self._index_ready = False
        self._logger = get_logger(__name__)

    def discover(self) -> list[Path]:
        """Return the ingestable document paths in the corpus."""
        return self._parser.discover()

    def ingest_all(self) -> IngestionSummary:
        """Ingest every discovered document in the corpus."""
        paths = self.discover()
        summary = IngestionSummary(discovered=len(paths))
        for path in paths:
            result = self.ingest_file(path)
            if result is None:
                continue
            summary.results.append(result)
            if result.skipped:
                summary.skipped += 1
            else:
                summary.ingested += 1
                summary.chunks += result.chunk_count
        return summary

    def ingest_file(self, path: Path) -> IngestionResult | None:
        """Ingest a single file; returns ``None`` if it could not be parsed."""
        try:
            document = self._parser.parse(path)
        except Exception as exc:  # noqa: BLE001 - keep ingesting the rest of the corpus
            self._logger.warning("ingest_parse_failed", path=str(path), error=str(exc))
            return None

        content_hash = _content_hash(document.content)

        with session_scope() as session:
            doc_repo = DocumentRepository(session)
            chunk_repo = ChunkRepository(session)

            existing = doc_repo.get_by_filename(document.filename)
            if existing is not None and existing.content_hash == content_hash:
                self._logger.info("ingest_skip_unchanged", filename=document.filename)
                return IngestionResult(existing.id, document.filename, existing.chunk_count, True)

            chunks = self._chunk_service.chunk_document(document)
            self._ensure_index()
            self._vector_store.upsert(chunks)

            self._persist(doc_repo, chunk_repo, document, chunks, content_hash)

        self._logger.info("ingest_complete", filename=document.filename, chunks=len(chunks))
        return IngestionResult(document.id, document.filename, len(chunks))

    def _ensure_index(self) -> None:
        if not self._index_ready:
            self._vector_store.ensure_index(self._embeddings.dimension)
            self._index_ready = True

    def _persist(
        self,
        doc_repo: DocumentRepository,
        chunk_repo: ChunkRepository,
        document: Document,
        chunks: list[Chunk],
        content_hash: str,
    ) -> None:
        """Write the document and its chunks to the relational store."""
        doc_repo.add(
            DocumentRow(
                id=document.id,
                filename=document.filename,
                content_hash=content_hash,
                status="completed",
                page_count=int(document.metadata.get("page_count", 0)),
                chunk_count=len(chunks),
                doc_metadata=dict(document.metadata),
            )
        )
        for chunk in chunks:
            chunk_repo.add(
                ChunkRow(
                    id=chunk.id,
                    document_id=document.id,
                    chunk_index=chunk.index,
                    text=chunk.text,
                    token_count=int(chunk.metadata.get("token_count", 0)),
                    vector_id=chunk.id,
                    chunk_metadata=self._chunk_service.generate_metadata(chunk),
                )
            )
