"""Ingest the document corpus into the vector store.

Usage::

    uv run python scripts/ingest.py

Discovers documents from ``RAGWATCHER_DATASET_DIR`` and runs the full ingestion
pipeline: parse -> chunk -> embed -> upsert into Pinecone, persisting document and
chunk rows to the relational store. Requires ``RAGWATCHER_OPENAI_API_KEY`` and
``RAGWATCHER_PINECONE_API_KEY`` to be set.
"""

from __future__ import annotations

from ragwatcher.logging import get_logger
from ragwatcher.services.ingestion_service import IngestionService

logger = get_logger("scripts.ingest")


def main() -> None:
    service = IngestionService()
    summary = service.ingest_all()

    print(f"Discovered {summary.discovered} document(s) in the corpus.")
    for result in summary.results:
        state = "skipped (unchanged)" if result.skipped else f"{result.chunk_count} chunk(s)"
        print(f"  - {result.filename}: {state}")

    print(
        f"\nIngested {summary.ingested} document(s) "
        f"({summary.chunks} chunk(s)), skipped {summary.skipped}."
    )
    logger.info(
        "ingest_complete",
        discovered=summary.discovered,
        ingested=summary.ingested,
        skipped=summary.skipped,
        chunks=summary.chunks,
    )


if __name__ == "__main__":
    main()
