"""Ingest the document corpus into the vector store.

Usage::

    uv run python scripts/ingest.py

Discovers documents from ``RAGWATCHER_DATASET_DIR`` and runs the ingestion
pipeline. Pipeline stages are placeholders in this phase, so this reports what it
*would* do and exits cleanly.
"""

from __future__ import annotations

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.logging import get_logger
from ragwatcher.services.document_parser import DocumentParser

logger = get_logger("scripts.ingest")


def main() -> None:
    parser = DocumentParser()
    paths = parser.discover()
    print(f"Discovered {len(paths)} document(s) in the corpus.")
    for path in paths:
        print(f"  - {path.name}")

    try:
        parser.parse_all()
    except NotImplementedYetError as exc:
        print(f"\nIngestion pipeline not implemented yet: {exc}")
        logger.info("ingest_stub_complete", discovered=len(paths))


if __name__ == "__main__":
    main()
