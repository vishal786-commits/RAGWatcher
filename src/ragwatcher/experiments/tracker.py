"""Experiment tracking interface.

Persists experiment configs + results and compares runs. Backed by the
``experiments`` table via :class:`ragwatcher.repositories.ExperimentRepository`.
"""

from __future__ import annotations

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.experiments.config import ExperimentConfig
from ragwatcher.logging import get_logger

logger = get_logger(__name__)


class ExperimentTracker:
    """Records experiments and produces comparisons.

    TODO: persist runs, execute a benchmark under a config, and diff results.
    """

    def start(self, name: str, config: ExperimentConfig) -> str:
        """Create a new experiment run and return its id."""
        raise NotImplementedYetError(
            "ExperimentTracker.start is scaffolded but not implemented yet."
        )

    def record_results(self, experiment_id: str, results: dict[str, float]) -> None:
        """Attach aggregate results to an experiment."""
        raise NotImplementedYetError(
            "ExperimentTracker.record_results is scaffolded but not implemented yet."
        )

    def compare(self, experiment_ids: list[str]) -> dict[str, object]:
        """Compare several experiments side by side."""
        raise NotImplementedYetError(
            "ExperimentTracker.compare is scaffolded but not implemented yet."
        )
