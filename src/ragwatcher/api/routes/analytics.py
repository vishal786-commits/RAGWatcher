"""Analytics endpoint — usage insights over queries and documents."""

from __future__ import annotations

from dataclasses import asdict
from typing import Annotated, Any

from fastapi import APIRouter, Depends

from ragwatcher.core.dependencies import get_analytics_service
from ragwatcher.services.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary", summary="Analytics summary")
def summary(
    service: Annotated[AnalyticsService, Depends(get_analytics_service)],
) -> dict[str, Any]:
    """Return aggregate usage insights (empty until data flows in)."""
    return asdict(service.summary())
