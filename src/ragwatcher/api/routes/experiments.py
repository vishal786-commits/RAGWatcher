"""Experiments endpoint — track and compare pipeline configurations."""

from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.database.session import get_session
from ragwatcher.repositories.experiment import ExperimentRepository
from ragwatcher.schemas.common import PlaceholderResponse

router = APIRouter(prefix="/experiments", tags=["experiments"])


@router.get("", summary="List experiments")
def list_experiments(
    db: Annotated[Session, Depends(get_session)],
    limit: int = 100,
    offset: int = 0,
) -> list[dict[str, Any]]:
    """List stored experiments (reads real rows; empty until any are created)."""
    repo = ExperimentRepository(db)
    return [
        {"id": e.id, "name": e.name, "status": e.status, "config": e.config}
        for e in repo.list(limit=limit, offset=offset)
    ]


@router.post("", response_model=PlaceholderResponse, summary="Create an experiment")
def create_experiment() -> PlaceholderResponse:
    """Create and run a new experiment.

    TODO: wire :class:`ExperimentService` to start and record runs.
    """
    raise NotImplementedYetError("Experiment creation is scaffolded but not implemented yet.")
