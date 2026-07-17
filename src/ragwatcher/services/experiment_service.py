"""ExperimentService — create, run and compare experiments."""

from __future__ import annotations

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.experiments.config import ExperimentConfig
from ragwatcher.experiments.tracker import ExperimentTracker
from ragwatcher.logging import get_logger


class ExperimentService:
    """Application service around :class:`ExperimentTracker`."""

    def __init__(self, tracker: ExperimentTracker | None = None) -> None:
        self._tracker = tracker or ExperimentTracker()
        self._logger = get_logger(__name__)

    def create(self, name: str, config: ExperimentConfig) -> str:
        """Create and start an experiment run."""
        self._logger.info("create_experiment", name=name)
        return self._tracker.start(name, config)

    def compare(self, experiment_ids: list[str]) -> dict[str, object]:
        """Compare several experiments."""
        return self._tracker.compare(experiment_ids)

    def list_experiments(self) -> list[dict[str, object]]:
        """List stored experiments.

        TODO: read from ``ExperimentRepository``.
        """
        raise NotImplementedYetError(
            "ExperimentService.list_experiments is scaffolded but not implemented yet."
        )
