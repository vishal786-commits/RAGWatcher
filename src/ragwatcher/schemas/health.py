"""Health-check schema."""

from __future__ import annotations

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Liveness/readiness payload."""

    status: str
    version: str
    environment: str
