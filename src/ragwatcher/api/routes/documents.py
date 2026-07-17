"""Documents endpoint — list and inspect ingested documents."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ragwatcher.database.session import get_session
from ragwatcher.repositories.document import DocumentRepository
from ragwatcher.schemas.common import Page
from ragwatcher.schemas.documents import DocumentSchema

router = APIRouter(prefix="/documents", tags=["documents"])


@router.get("", response_model=Page[DocumentSchema], summary="List documents")
def list_documents(
    db: Annotated[Session, Depends(get_session)],
    limit: int = 100,
    offset: int = 0,
) -> Page[DocumentSchema]:
    """List ingested documents (reads real rows; empty until ingestion runs)."""
    repo = DocumentRepository(db)
    documents = repo.list(limit=limit, offset=offset)
    return Page[DocumentSchema](
        items=[DocumentSchema.model_validate(d) for d in documents],
        total=repo.count(),
        limit=limit,
        offset=offset,
    )
