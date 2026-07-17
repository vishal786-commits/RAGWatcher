"""Upload endpoint — accept a document for ingestion."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, File, UploadFile

from ragwatcher.core.dependencies import get_document_parser
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.schemas.documents import UploadResponse
from ragwatcher.services.document_parser import DocumentParser

router = APIRouter(prefix="/upload", tags=["upload"])


@router.post("", response_model=UploadResponse, summary="Upload a document")
async def upload(
    _parser: Annotated[DocumentParser, Depends(get_document_parser)],
    file: Annotated[UploadFile, File(description="A document to ingest")],
) -> UploadResponse:
    """Accept a document and kick off ingestion.

    TODO: persist the file, parse -> chunk -> embed -> store, and return the id.
    """
    raise NotImplementedYetError("Document upload/ingestion is scaffolded but not implemented yet.")
