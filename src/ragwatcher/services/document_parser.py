"""DocumentParser service — discover, parse and register source documents."""

from __future__ import annotations

from pathlib import Path

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import Document
from ragwatcher.ingestion.loader import DocumentLoader
from ragwatcher.ingestion.parser import BaseParser, PdfParser
from ragwatcher.logging import get_logger


class DocumentParser:
    """Loads files from the corpus and parses them into :class:`Document` objects."""

    def __init__(
        self,
        loader: DocumentLoader | None = None,
        parser: BaseParser | None = None,
    ) -> None:
        self._loader = loader or DocumentLoader()
        self._parser = parser or PdfParser()
        self._logger = get_logger(__name__)

    def discover(self) -> list[Path]:
        """Return all ingestable document paths in the corpus."""
        return self._loader.discover()

    def parse(self, path: Path) -> Document:
        """Parse a single file into a :class:`Document`.

        TODO: dispatch by file type and clean extracted text.
        """
        self._logger.info("parse_document", path=str(path))
        return self._parser.parse(path)

    def parse_all(self) -> list[Document]:
        """Parse every discovered document."""
        raise NotImplementedYetError(
            "DocumentParser.parse_all is scaffolded but not implemented yet."
        )
