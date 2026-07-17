"""Document parsers — extract clean text from source files.

Parsing is delegated to LangChain document loaders (``PyPDFLoader`` for PDFs)
behind the :class:`BaseParser` interface, so the rest of the pipeline continues
to work against the framework-agnostic :class:`ragwatcher.core.types.Document`.
"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from pathlib import Path

from ragwatcher.core.exceptions import IngestionError
from ragwatcher.core.types import Document
from ragwatcher.logging import get_logger
from ragwatcher.utils.ids import new_id

logger = get_logger(__name__)

_WHITESPACE_RE = re.compile(r"[ \t]+")
_BLANKLINES_RE = re.compile(r"\n{3,}")


def _clean(text: str) -> str:
    """Collapse runs of spaces/tabs and excess blank lines."""
    text = _WHITESPACE_RE.sub(" ", text)
    text = _BLANKLINES_RE.sub("\n\n", text)
    return text.strip()


class BaseParser(ABC):
    """Parses a file path into a :class:`Document` with extracted text."""

    @abstractmethod
    def parse(self, path: Path) -> Document:
        """Extract and clean the text content of ``path``."""
        raise NotImplementedError


class PdfParser(BaseParser):
    """Extract text from PDF files using LangChain's ``PyPDFLoader`` (pypdf)."""

    def parse(self, path: Path) -> Document:
        from langchain_community.document_loaders import PyPDFLoader

        try:
            pages = PyPDFLoader(str(path)).load()
        except Exception as exc:  # noqa: BLE001 - surfaced as a domain error
            raise IngestionError(f"Failed to parse PDF {path.name}: {exc}") from exc

        content = _clean("\n\n".join(page.page_content for page in pages))
        return Document(
            id=new_id(),
            filename=path.name,
            content=content,
            metadata={"page_count": len(pages), "source": str(path)},
        )


class TextParser(BaseParser):
    """Extract text from plain-text and Markdown files."""

    def parse(self, path: Path) -> Document:
        try:
            content = _clean(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001 - surfaced as a domain error
            raise IngestionError(f"Failed to read {path.name}: {exc}") from exc

        return Document(
            id=new_id(),
            filename=path.name,
            content=content,
            metadata={"page_count": 1, "source": str(path)},
        )
