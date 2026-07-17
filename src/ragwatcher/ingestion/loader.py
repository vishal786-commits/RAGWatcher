"""Discover candidate documents from the configured corpus directory."""

from __future__ import annotations

from pathlib import Path

from ragwatcher.config.settings import get_settings
from ragwatcher.logging import get_logger

logger = get_logger(__name__)

_SUPPORTED_SUFFIXES = {".pdf", ".txt", ".md"}


class DocumentLoader:
    """Enumerates ingestable files from the corpus directory.

    Corpus-agnostic: point ``RAGWATCHER_DATASET_DIR`` at any folder of documents.
    """

    def __init__(self, dataset_dir: str | None = None) -> None:
        self._dataset_dir = Path(dataset_dir or get_settings().dataset_dir)

    def discover(self) -> list[Path]:
        """Return supported document paths under the corpus directory."""
        if not self._dataset_dir.exists():
            logger.warning("dataset_dir_missing", path=str(self._dataset_dir))
            return []
        return sorted(
            p
            for p in self._dataset_dir.rglob("*")
            if p.is_file() and p.suffix.lower() in _SUPPORTED_SUFFIXES
        )
