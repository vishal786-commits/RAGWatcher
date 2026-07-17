"""SQLAlchemy ORM models.

Importing this package registers every model on ``Base.metadata`` so
``create_all`` / Alembic autogenerate can see the full schema.
"""

from __future__ import annotations

from ragwatcher.models.benchmark import BenchmarkItem
from ragwatcher.models.chunk import Chunk
from ragwatcher.models.document import Document
from ragwatcher.models.evaluation import Evaluation
from ragwatcher.models.experiment import Experiment
from ragwatcher.models.monitoring import MonitoringMetric
from ragwatcher.models.prompt_version import PromptVersion
from ragwatcher.models.query import Query
from ragwatcher.models.request_log import RequestLog
from ragwatcher.models.user import User

__all__ = [
    "BenchmarkItem",
    "Chunk",
    "Document",
    "Evaluation",
    "Experiment",
    "MonitoringMetric",
    "PromptVersion",
    "Query",
    "RequestLog",
    "User",
]
