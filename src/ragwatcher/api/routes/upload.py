"""Upload endpoint — accept a document for ingestion."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, File, UploadFile

from ragwatcher.config.settings import get_settings
from ragwatcher.core.dependencies import get_ingestion_service
from ragwatcher.core.exceptions import IngestionError
from ragwatcher.schemas.documents import UploadResponse
from ragwatcher.services.ingestion_service import IngestionService

router = APIRouter(prefix="/upload", tags=["upload"])


@router.post("", response_model=UploadResponse, summary="Upload a document")
async def upload(
    service: Annotated[IngestionService, Depends(get_ingestion_service)],
    file: Annotated[UploadFile, File(description="A document to ingest")],
) -> UploadResponse:
    """Persist the uploaded file to the corpus, then parse -> chunk -> embed -> store."""
    filename = Path(file.filename or "upload").name
    dataset_dir = Path(get_settings().dataset_dir)
    dataset_dir.mkdir(parents=True, exist_ok=True)
    target = dataset_dir / filename
    target.write_bytes(await file.read())

    result = service.ingest_file(target)
    if result is None:
        raise IngestionError(f"Could not ingest {filename}")

    return UploadResponse(
        document_id=result.document_id,
        filename=result.filename,
        status="skipped" if result.skipped else "completed",
    )
