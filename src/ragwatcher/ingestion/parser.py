"""Document parsers — extract clean text from source files."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import Document
from ragwatcher.logging import get_logger

logger = get_logger(__name__)


class BaseParser(ABC):
    """Parses a file path into a :class:`Document` with extracted text."""

    @abstractmethod
    def parse(self, path: Path) -> Document:
        """Extract and clean the text content of ``path``."""
        raise NotImplementedError


class PdfParser(BaseParser):
    """Extract text from PDF files (placeholder — will use ``pypdf``).

    TODO: extract per-page text, clean whitespace/headers/footers, and populate
    metadata (page count, source filename).
    """

    def parse(self, path: Path) -> Document:
        raise NotImplementedYetError("PdfParser.parse is scaffolded but not implemented yet.")
