"""Document + upload schemas."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DocumentSchema(BaseModel):
    """A document as exposed by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    filename: str
    status: str
    page_count: int = 0
    chunk_count: int = 0
    created_at: datetime | None = None


class UploadResponse(BaseModel):
    """Result of accepting an uploaded document for ingestion."""

    document_id: str
    filename: str
    status: str = "accepted"
