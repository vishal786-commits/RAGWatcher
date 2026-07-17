"""Document repository."""

from __future__ import annotations

from sqlalchemy import select

from ragwatcher.models.document import Document
from ragwatcher.repositories.base import Repository


class DocumentRepository(Repository[Document]):
    """Persistence for :class:`Document` rows."""

    model = Document

    def get_by_filename(self, filename: str) -> Document | None:
        """Return the document with the given filename, if any."""
        stmt = select(Document).where(Document.filename == filename)
        return self.session.scalars(stmt).first()
