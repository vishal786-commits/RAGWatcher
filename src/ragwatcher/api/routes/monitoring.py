"""Monitoring endpoint — platform health and quality dashboards."""

from __future__ import annotations

from dataclasses import asdict
from typing import Annotated, Any

from fastapi import APIRouter, Depends

from ragwatcher.core.dependencies import get_monitoring_service
from ragwatcher.services.monitoring_service import MonitoringService

router = APIRouter(prefix="/monitoring", tags=["monitoring"])


@router.get("/snapshot", summary="Current monitoring snapshot")
def snapshot(
    service: Annotated[MonitoringService, Depends(get_monitoring_service)],
) -> dict[str, Any]:
    """Return aggregate health/quality metrics (empty until data flows in)."""
    return asdict(service.snapshot())


@router.get("/metrics/{metric}/daily", summary="Daily metric series")
def daily(
    metric: str,
    service: Annotated[MonitoringService, Depends(get_monitoring_service)],
) -> list[dict[str, object]]:
    """Return the daily time series for a metric."""
    return service.daily(metric)
