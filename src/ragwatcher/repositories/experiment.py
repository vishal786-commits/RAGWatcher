"""Experiment repository."""

from __future__ import annotations

from ragwatcher.models.experiment import Experiment
from ragwatcher.repositories.base import Repository


class ExperimentRepository(Repository[Experiment]):
    """Persistence for :class:`Experiment` rows."""

    model = Experiment
