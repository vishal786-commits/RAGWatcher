"""Benchmark endpoint — list and run benchmark datasets."""

from __future__ import annotations

from fastapi import APIRouter

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.schemas.common import PlaceholderResponse

router = APIRouter(prefix="/benchmark", tags=["benchmark"])


@router.get("/datasets", response_model=list[str], summary="List benchmark datasets")
def list_datasets() -> list[str]:
    """List available benchmark datasets.

    TODO: read datasets from storage; returns empty for now.
    """
    return []


@router.post("/run", response_model=PlaceholderResponse, summary="Run a benchmark")
def run_benchmark() -> PlaceholderResponse:
    """Run a benchmark dataset through the pipeline.

    TODO: wire the independent :class:`BenchmarkRunner`.
    """
    raise NotImplementedYetError("Benchmark runs are scaffolded but not implemented yet.")
