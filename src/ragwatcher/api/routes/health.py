"""Health endpoint — the one fully-implemented route in this phase."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends

from ragwatcher import __version__
from ragwatcher.config.settings import Settings
from ragwatcher.core.dependencies import settings_dependency
from ragwatcher.schemas.health import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse, summary="Liveness/readiness check")
def health(settings: Annotated[Settings, Depends(settings_dependency)]) -> HealthResponse:
    """Return service status, version and environment."""
    return HealthResponse(
        status="ok",
        version=__version__,
        environment=settings.environment,
    )
