"""Repository CRUD tests against the isolated SQLite database."""

from __future__ import annotations

from sqlalchemy.orm import Session

from ragwatcher.repositories.document import DocumentRepository


def test_document_repository_crud(db_session: Session) -> None:
    repo = DocumentRepository(db_session)
    doc = repo.create(filename="policy.pdf", status="pending")
    db_session.flush()

    assert repo.get(doc.id) is not None
    assert repo.get_by_filename("policy.pdf") is not None
    assert repo.count() >= 1

    repo.delete(doc)
    assert repo.get(doc.id) is None
