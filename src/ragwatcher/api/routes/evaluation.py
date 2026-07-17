"""Evaluation endpoint — inspect metrics and trigger evaluations."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends

from ragwatcher.core.dependencies import get_evaluation_service
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.schemas.common import PlaceholderResponse
from ragwatcher.services.evaluation_service import EvaluationService

router = APIRouter(prefix="/evaluation", tags=["evaluation"])


@router.get("/metrics", response_model=list[str], summary="List available metrics")
def list_metrics(
    service: Annotated[EvaluationService, Depends(get_evaluation_service)],
) -> list[str]:
    """Return every registered evaluation metric across all layers."""
    return service.available_metrics()


@router.post("/run", response_model=PlaceholderResponse, summary="Run evaluation")
def run_evaluation(
    _service: Annotated[EvaluationService, Depends(get_evaluation_service)],
) -> PlaceholderResponse:
    """Run evaluation over stored requests or a benchmark.

    TODO: load pipeline contexts and evaluate them.
    """
    raise NotImplementedYetError("Batch evaluation is scaffolded but not implemented yet.")
