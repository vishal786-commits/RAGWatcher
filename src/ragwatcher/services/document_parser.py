"""DocumentParser service — discover, parse and register source documents."""

from __future__ import annotations

from pathlib import Path

from ragwatcher.core.types import Document
from ragwatcher.ingestion.loader import DocumentLoader
from ragwatcher.ingestion.parser import BaseParser, PdfParser, TextParser
from ragwatcher.logging import get_logger


class DocumentParser:
    """Loads files from the corpus and parses them into :class:`Document` objects."""

    def __init__(
        self,
        loader: DocumentLoader | None = None,
        pdf_parser: BaseParser | None = None,
        text_parser: BaseParser | None = None,
    ) -> None:
        self._loader = loader or DocumentLoader()
        self._pdf_parser = pdf_parser or PdfParser()
        self._text_parser = text_parser or TextParser()
        self._logger = get_logger(__name__)

    def discover(self) -> list[Path]:
        """Return all ingestable document paths in the corpus."""
        return self._loader.discover()

    def _parser_for(self, path: Path) -> BaseParser:
        """Select a parser based on the file extension."""
        return self._pdf_parser if path.suffix.lower() == ".pdf" else self._text_parser

    def parse(self, path: Path) -> Document:
        """Parse a single file into a :class:`Document`, dispatching by file type."""
        self._logger.info("parse_document", path=str(path))
        return self._parser_for(path).parse(path)

    def parse_all(self) -> list[Document]:
        """Parse every discovered document, skipping (and logging) failures."""
        documents: list[Document] = []
        for path in self.discover():
            try:
                documents.append(self.parse(path))
            except Exception as exc:  # noqa: BLE001 - keep ingesting the rest
                self._logger.warning("parse_document_failed", path=str(path), error=str(exc))
        return documents
