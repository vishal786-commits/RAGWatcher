"""The set of knobs an experiment can vary.

Every field here is a dimension the platform can compare across runs. Serialised
into ``Experiment.config`` for storage.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class ExperimentConfig:
    """A fully-specified pipeline configuration under test."""

    embedding_model: str = "text-embedding-3-small"
    chunk_size: int = 1000
    chunk_overlap: int = 150
    prompt_version: str = "v1"
    retriever_version: str = "dense"
    reranker_version: str = "noop"
    llm_model: str = "gpt-4o-mini"
    top_k: int = 5
    rerank_top_n: int = 3

    def as_dict(self) -> dict[str, Any]:
        """Serialise the config for persistence."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ExperimentConfig:
        """Rebuild a config from stored data, ignoring unknown keys."""
        known = {k: v for k, v in data.items() if k in cls.__dataclass_fields__}
        return cls(**known)
