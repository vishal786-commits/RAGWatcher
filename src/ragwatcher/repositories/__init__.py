"""Repository layer — the only place that talks to the ORM directly.

Services depend on repositories (not on ``Session`` or models) so persistence can
evolve independently of business logic.
"""

from __future__ import annotations

from ragwatcher.repositories.base import Repository
from ragwatcher.repositories.benchmark import BenchmarkRepository
from ragwatcher.repositories.chunk import ChunkRepository
from ragwatcher.repositories.document import DocumentRepository
from ragwatcher.repositories.evaluation import EvaluationRepository
from ragwatcher.repositories.experiment import ExperimentRepository
from ragwatcher.repositories.monitoring import MonitoringRepository
from ragwatcher.repositories.prompt_version import PromptVersionRepository
from ragwatcher.repositories.query import QueryRepository
from ragwatcher.repositories.request_log import RequestLogRepository

__all__ = [
    "BenchmarkRepository",
    "ChunkRepository",
    "DocumentRepository",
    "EvaluationRepository",
    "ExperimentRepository",
    "MonitoringRepository",
    "PromptVersionRepository",
    "QueryRepository",
    "Repository",
    "RequestLogRepository",
]
